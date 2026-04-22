```mermaid
flowchart TD
    START([🌙 START\nGood evening...]) --> A1_OPEN

    A1_OPEN{🌤️ A1_OPEN\nIf today were a weather report...} --> A1_D1

    A1_D1{Decision:\nSunny/Unpredictable\nvs Cloudy/Stormy} -->|Sunny or Unpredictable| A1_Q_AGENCY_HIGH
    A1_D1 -->|Cloudy or Stormy| A1_Q_AGENCY_LOW

    A1_Q_AGENCY_HIGH{A1_Q_AGENCY_HIGH\nWhat made things work?} --> A1_D2_HIGH
    A1_Q_AGENCY_LOW{A1_Q_AGENCY_LOW\nWhere did your attention go?} --> A1_D2_LOW

    A1_D2_HIGH{Decision:\nPrepared/Adapted/Team\nvs Luck} -->|Prepared, Adapted, or Team| A1_Q_CHOICE_INT
    A1_D2_HIGH -->|Luck| A1_Q_CHOICE_EXT
    A1_D2_LOW{Decision:\nOwn control\nvs Others/Wait} -->|Own control| A1_Q_CHOICE_INT
    A1_D2_LOW -->|Others/Wait| A1_Q_CHOICE_EXT

    A1_Q_CHOICE_INT{A1_Q_CHOICE_INT\nThink of one moment that\ndidn't go as planned...} --> A1_D3
    A1_Q_CHOICE_EXT{A1_Q_CHOICE_EXT\nWhen something blocked\nyou...} --> A1_D3

    A1_D3{Decision:\nRoute to reflection} -->|Agency shown| A1_R_INTERNAL
    A1_D3 -->|Noticed but didn't act| A1_R_EDGE
    A1_D3 -->|Reframed mid-session| A1_R_TURNING
    A1_D3 -->|External attribution| A1_R_EXTERNAL

    A1_R_INTERNAL[💡 A1_R_INTERNAL\nYou stayed in the\ndriver's seat today] --> BRIDGE_1_2
    A1_R_EDGE[💡 A1_R_EDGE\nWhere's the smallest\nchoice I could make?] --> BRIDGE_1_2
    A1_R_TURNING[💡 A1_R_TURNING\nI had more influence\nthan I thought] --> BRIDGE_1_2
    A1_R_EXTERNAL[💡 A1_R_EXTERNAL\nSomewhere you made\na call. That was yours.] --> BRIDGE_1_2

    BRIDGE_1_2[🌉 BRIDGE_1_2\nLet's shift — from how\nyou handled today to\nwhat you gave.] --> A2_OPEN

    %% ─── AXIS 2 ──────────────────────────────────────────────────────────────
    A2_OPEN{🤝 A2_OPEN\nThink about your interactions today...} --> A2_D1
    A2_D1{Decision:\nGiving/Equal\nvs Receiving/Absent} -->|Giving or Equal| A2_Q_CONTRIB_HIGH
    A2_D1 -->|Receiving or Absent| A2_Q_ENTITLE_PROBE

    A2_Q_CONTRIB_HIGH{A2_Q_CONTRIB_HIGH\nDid you do something\nbeyond your role?} --> A2_D2_HIGH
    A2_Q_ENTITLE_PROBE{A2_Q_ENTITLE_PROBE\nWhen you think about\nrecognition at work...} --> A2_D2_LOW

    A2_D2_HIGH{Decision:\nYes beyond role\nvs No / unsure} -->|Yes helped/fixed| A2_Q_WHY_GAVE
    A2_D2_HIGH -->|Stayed in lane / unsure| A2_Q_FRICTION
    A2_D2_LOW{Decision:\nSeen or neutral\nvs Gap or frustrated} -->|Seen or neutral| A2_Q_FRICTION
    A2_D2_LOW -->|Gap or frustrated| A2_Q_WHY_GAVE
    A2_D2_LOW -->|Expect recognition| A2_Q_COST

    A2_Q_WHY_GAVE{A2_Q_WHY_GAVE\nWhat's the honest pull\nwhen you give?} --> A2_D3
    A2_Q_FRICTION{A2_Q_FRICTION\nWas there a moment\nsomeone needed something?} --> A2_D3
    A2_Q_COST{A2_Q_COST\nWhen did you last give\nexpecting nothing back?} --> A2_D3

    A2_D3{Decision:\nRoute to reflection} -->|Pure giving| A2_R_CONTRIBUTION
    A2_D3 -->|Mixed motives| A2_R_MIXED
    A2_D3 -->|Noticed but didn't act| A2_R_NOTICING
    A2_D3 -->|Scoreboard running| A2_R_ENTITLEMENT

    A2_R_CONTRIBUTION[💡 A2_R_CONTRIBUTION\nYou gave without\nrequiring a return] --> BRIDGE_2_3
    A2_R_MIXED[💡 A2_R_MIXED\nHonest mix of care\nand hope of recognition] --> BRIDGE_2_3
    A2_R_NOTICING[💡 A2_R_NOTICING\nYou noticed — that's\nfurther than most] --> BRIDGE_2_3
    A2_R_ENTITLEMENT[💡 A2_R_ENTITLEMENT\nThe scoreboard shapes\nevery interaction] --> BRIDGE_2_3

    BRIDGE_2_3[🌉 BRIDGE_2_3\nOne more shift — from\nwhat you gave to who\nwas in your line of sight] --> A3_OPEN

    %% ─── AXIS 3 ──────────────────────────────────────────────────────────────
    A3_OPEN{🔭 A3_OPEN\nWhen you replay today's\nbiggest challenge — who\ncomes into focus?} --> A3_D1

    A3_D1{Decision:\n4-way split on\nradius of concern} -->|Mainly me| A3_Q_SELF
    A3_D1 -->|My team| A3_Q_TEAM
    A3_D1 -->|A specific colleague| A3_Q_OTHER
    A3_D1 -->|End user / customer| A3_Q_WIDE

    A3_Q_SELF{A3_Q_SELF\nWas anyone else\nnavigating something difficult?} --> A3_D2_SELF
    A3_Q_TEAM{A3_Q_TEAM\nWas there someone\ncarrying more weight?} --> A3_D2_TEAM
    A3_Q_OTHER{A3_Q_OTHER\nDid you do anything\nwith that awareness?} --> A3_D2_OTHER
    A3_Q_WIDE{A3_Q_WIDE\nHow often does the\nend-user frame appear?} --> A3_D2_WIDE

    A3_D2_SELF{Decision} -->|Aware but focused on self / didn't look| A3_R_SELF
    A3_D2_SELF -->|Checked in| A3_R_EXPANDING
    A3_D2_TEAM{Decision} -->|Acknowledged someone| A3_R_EXPANDING
    A3_D2_TEAM -->|Noticed but didn't say anything| A3_R_TEAM
    A3_D2_OTHER{Decision} -->|Reached out or acknowledged| A3_R_ALTROCENTRIC
    A3_D2_OTHER -->|Noticed but didn't act / unsure| A3_R_EXPANDING
    A3_D2_WIDE{Decision} -->|Regularly| A3_R_ALTROCENTRIC
    A3_D2_WIDE -->|Occasionally| A3_R_TEAM
    A3_D2_WIDE -->|Rarely / never| A3_R_SELF

    A3_R_SELF[💡 A3_R_SELF\nLens mostly on yourself.\nSuffering gets heavier\nwhen fully self-referential] --> SUMMARY
    A3_R_TEAM[💡 A3_R_TEAM\nYou were in 'we' territory.\nNaming what you see\nchanges the air.] --> SUMMARY
    A3_R_EXPANDING[💡 A3_R_EXPANDING\nYou noticed beyond yourself.\nAwareness trains attention.] --> SUMMARY
    A3_R_ALTROCENTRIC[💡 A3_R_ALTROCENTRIC\nYour radius was wide.\nOrienting outward is the\npeak of development.] --> SUMMARY

    SUMMARY[📋 SUMMARY\nHere's what today\nlooked like across\nall three axes...] --> END
    END([✨ END\nSee you tomorrow.])

    %% Styling
    classDef startEnd fill:#2d2d44,stroke:#7c6af7,color:#fff,rx:20
    classDef question fill:#1a3a4a,stroke:#4a9bbe,color:#e8f4f8
    classDef decision fill:#3a2d1a,stroke:#c4822a,color:#fef3e2
    classDef reflection fill:#1a3a1a,stroke:#4a9b4a,color:#e8f8e8
    classDef bridge fill:#3a1a3a,stroke:#9b4a9b,color:#f8e8f8
    classDef summary fill:#2d1a1a,stroke:#be4a4a,color:#f8e8e8

    class START,END startEnd
    class A1_OPEN,A1_Q_AGENCY_HIGH,A1_Q_AGENCY_LOW,A1_Q_CHOICE_INT,A1_Q_CHOICE_EXT question
    class A2_OPEN,A2_Q_CONTRIB_HIGH,A2_Q_ENTITLE_PROBE,A2_Q_WHY_GAVE,A2_Q_FRICTION,A2_Q_COST question
    class A3_OPEN,A3_Q_SELF,A3_Q_TEAM,A3_Q_OTHER,A3_Q_WIDE question
    class A1_D1,A1_D2_HIGH,A1_D2_LOW,A1_D3,A2_D1,A2_D2_HIGH,A2_D2_LOW,A2_D3,A3_D1,A3_D2_SELF,A3_D2_TEAM,A3_D2_OTHER,A3_D2_WIDE decision
    class A1_R_INTERNAL,A1_R_EDGE,A1_R_TURNING,A1_R_EXTERNAL reflection
    class A2_R_CONTRIBUTION,A2_R_MIXED,A2_R_NOTICING,A2_R_ENTITLEMENT reflection
    class A3_R_SELF,A3_R_TEAM,A3_R_EXPANDING,A3_R_ALTROCENTRIC reflection
    class BRIDGE_1_2,BRIDGE_2_3 bridge
    class SUMMARY summary
```
