import json
import os
import sys
import time

# load the json tree file
def load_tree(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # map nodes by id for easier lookup
    nodes = {node["id"]: node for node in data["nodes"]}
    return {
        "nodes": nodes,
        "carry_forward": data["carry_forward_templates"],
        "axis_summaries": data["axis_summary_templates"],
    }

# keeps track of what the user answers and their scores

class SessionState:
    def __init__(self):
        self.answers = {}  # saves user answers (node_id -> text)
        self.signals = {}  # tracks their psychological state scores
        self.last_question_parent = None

    def record_answer(self, node_id, answer):
        self.answers[node_id] = answer

    def record_signal(self, signal):
        if signal:
            # increment the signal count
            self.signals[signal] = self.signals.get(signal, 0) + 1

    def dominant(self, axis, poles):
        # find out which pole has the highest score
        counts = {p: self.signals.get(f"{axis}:{p}", 0) for p in poles}
        return max(counts, key=counts.get)

    def interpolate(self, text):
        # swap out the placeholders in the text with actual answers
        for node_id, answer in self.answers.items():
            text = text.replace(f"{{{node_id}.answer}}", answer)
        return text


# --- terminal display stuff ---

# colors for printing
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
PURPLE = "\033[95m"
GRAY = "\033[90m"
WHITE = "\033[97m"

def clear():
    # clear the screen based on OS
    os.system("cls" if os.name == "nt" else "clear")

def print_divider(char="-", color=GRAY):
    # using simple hyphen instead of fancy unicode so it doesn't break windows
    width = 60
    print(f"{color}{char * width}{RESET}")

def slow_print(text, delay=0.018, color=WHITE):
    # print text letter by letter so it feels like someone is typing it
    for char in text:
        sys.stdout.write(f"{color}{char}{RESET}")
        sys.stdout.flush()
        time.sleep(delay)
    print()

def print_node_text(text, node_type):
    clear()
    print_divider()

    if node_type == "start":
        slow_print(f"\n  {text}\n", color=CYAN)
    elif node_type == "bridge":
        slow_print(f"\n  {PURPLE}— {text} —{RESET}\n")
    elif node_type == "reflection":
        print(f"\n{YELLOW}  💡 {RESET}")
        slow_print(f"  {text}\n", delay=0.015, color=YELLOW)
    elif node_type == "summary":
        slow_print(f"\n{GREEN}  {text}\n{RESET}", delay=0.012, color=GREEN)
    elif node_type == "end":
        slow_print(f"\n  {text}\n", color=CYAN)
    else:
        slow_print(f"\n  {text}\n", color=WHITE)

    print_divider()

def ask_question(question_text, options):
    print(f"\n  {BOLD}{question_text}{RESET}\n")
    for i, opt in enumerate(options, 1):
        print(f"  {DIM}[{i}]{RESET}  {opt}")
    print()

    while True:
        try:
            raw = input(f"  {CYAN}Your choice (1-{len(options)}): {RESET}").strip()
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                selected = options[idx]
                print(f"\n  {GRAY}-> {selected}{RESET}\n")
                time.sleep(0.8)
                return selected
            else:
                print(f"  {YELLOW}Please enter a number between 1 and {len(options)}.{RESET}")
        except (ValueError, KeyboardInterrupt):
            print(f"  {YELLOW}Please enter a valid number.{RESET}")

def wait_for_continue():
    try:
        input(f"  {GRAY}[Press Enter to continue]{RESET}")
    except KeyboardInterrupt:
        pass


# --- routing logic ---

def parse_decision_options(options, state, parent_id):
    """
    Decision nodes encode routing rules in their options list.
    Supported patterns:
      answer=X:TARGET_ID
      answer=X|Y:TARGET_ID
      parent=P AND answer=X:TARGET_ID
      parent=P AND answer=X|Y:TARGET_ID
    Returns the target node ID.
    """
    last_answer = state.answers.get(parent_id, "")

    for rule in options:
        if ":" not in rule:
            continue
        condition, target = rule.rsplit(":", 1)
        target = target.strip()

        if " AND " in condition:
            # pattern: parent=P AND answer=X|Y
            parts = [p.strip() for p in condition.split(" AND ")]
            parent_cond = next((p for p in parts if p.startswith("parent=")), None)
            answer_cond = next((p for p in parts if p.startswith("answer=")), None)

            if parent_cond and answer_cond:
                expected_parent = parent_cond.split("=", 1)[1].strip()
                expected_answers = [a.strip() for a in answer_cond.split("=", 1)[1].split("|")]

                if expected_parent == state.last_question_parent and last_answer in expected_answers:
                    return target
        else:
            # pattern: answer=X|Y
            expected_answers = [a.strip() for a in condition.split("=", 1)[1].split("|")]
            if last_answer in expected_answers:
                return target

    return None


def find_children(nodes, parent_id):
    # just grab all nodes that have this node as parent
    return [n for n in nodes.values() if n.get("parentId") == parent_id]


def get_next_node(node, nodes, state):
    # Determine next node ID from a regular node
    if node.get("target"):
        return node["target"] # explicit target overrides kids
    
    # just return the first child if there's no target
    children = find_children(nodes, node["id"])
    if children:
        return children[0]["id"]
    return None


# --- build the final reflection ---

def build_summary(node, state, tree):
    tmpl = node["text"]
    axis_s = tree["axis_summaries"]
    cf = tree["carry_forward"]

    ax1 = state.dominant("axis1", ["internal", "external"])
    ax2 = state.dominant("axis2", ["contribution", "entitlement"])
    ax3 = state.dominant("axis3", ["altrocentric", "team", "self_centric"])

    ax1_label = axis_s["axis1"][ax1]
    ax2_label = axis_s["axis2"][ax2]
    ax3_label = axis_s["axis3"].get(ax3, ax3)

    key = f"axis1:{ax1}+axis2:{ax2}+axis3:{ax3}"
    carry = cf.get(key, "What's one thing I want to do differently tomorrow?")

    result = (tmpl
              .replace("{axis1.summary}", ax1_label)
              .replace("{axis1.dominant}", ax1)
              .replace("{axis2.summary}", ax2_label)
              .replace("{axis2.dominant}", ax2)
              .replace("{axis3.summary}", ax3_label)
              .replace("{axis3.dominant}", ax3)
              .replace("{carry_forward}", carry))

    result = state.interpolate(result)
    return result


# --- main loop ---

def walk_tree(tree):
    nodes = tree["nodes"]
    state = SessionState()
    current_id = "START"

    # loop through the nodes until we hit the end
    while current_id:
        node = nodes.get(current_id)
        if not node:
            print(f"\n[Error: could not find node '{current_id}']\n")
            break

        ntype = node.get("type", "unknown")

        # process text
        if ntype == "summary":
            display_text = build_summary(node, state, tree)
        else:
            display_text = state.interpolate(node.get("text", ""))

        print_node_text(display_text, ntype)

        if node.get("signal"):
            state.record_signal(node["signal"])

        # figure out what node comes next based on the type
        if ntype in ("start", "bridge"):
            time.sleep(1.5) # pause a little
            next_id = node.get("target") or (find_children(nodes, current_id) or [{}])[0].get("id")

        elif ntype == "question":
            options = node.get("options", [])
            selected = ask_question(display_text, options)
            state.record_answer(current_id, selected)
            state.last_question_parent = current_id
            next_id = get_next_node(node, nodes, state)

        elif ntype == "decision":
            next_id = parse_decision_options(
                node.get("options", []),
                state,
                state.last_question_parent or ""
            )
            if not next_id:
                # fallback: first child
                children = find_children(nodes, current_id)
                next_id = children[0]["id"] if children else None

        elif ntype == "reflection":
            wait_for_continue()
            next_id = node.get("target") or (find_children(nodes, current_id) or [{}])[0].get("id")

        elif ntype == "summary":
            wait_for_continue()
            next_id = node.get("target") or (find_children(nodes, current_id) or [{}])[0].get("id")

        elif ntype == "end":
            time.sleep(2)
            break

        else:
            next_id = get_next_node(node, nodes, state)

        current_id = next_id

    print(f"\n{GRAY}{'-'*60}{RESET}\n")


if __name__ == "__main__":
    # figure out where the json file is
    script_dir = os.path.dirname(os.path.abspath(__file__))
    tree_path = os.path.join(script_dir, "..", "tree", "reflection-tree.json")

    # allow passing in a different tree file via args
    if len(sys.argv) > 1:
        tree_path = sys.argv[1]

    if not os.path.exists(tree_path):
        print(f"Error: can't find the tree file at '{tree_path}'")
        print("How to run: python agent.py [path/to/reflection-tree.json]")
        sys.exit(1)

    tree = load_tree(tree_path)
    print(f"\n{GRAY}Loaded {len(tree['nodes'])} nodes from the tree.{RESET}")
    time.sleep(1)

    try:
        walk_tree(tree)
    except KeyboardInterrupt:
        print(f"\n\n{GRAY}Session ended by user. Catch you later!{RESET}\n")
