# -*- coding: utf-8 -*-
"""with예준 — 유닛별 Exercises 연습문제.

Grammar in Use Intermediate 의 Exercises 형식(빈칸 채우기 · 알맞은 형태 고르기 ·
의문문/부정문 만들기 · 어법상 바른 문장 찾기 · 어순 배열 · 대화 완성)으로 쓴
문장 연습문제입니다. 발음기호 문제와 '뜻 고르기' 어휘 문제는 쓰지 않습니다.

형식 (build.py 의 questions 튜플과 같습니다):
  (kind, sub, target, prompt, [보기 4개], 정답 번호, 해설)

  kind   : 'bunpo'(문법·형태) / 'bunsho'(문장·대화)
  sub    : 문제 위에 보이는 안내 줄
  target : 그 유닛의 문법 항목 'g1' 또는 'g2'
  prompt : 문제 문장 (빈칸은 ___)
  해설   : 정답과 오답을 한국어로 짧게 설명

Unit 1 은 사용자가 보내준 책 사진의 Exercises 1.1 ~ 1.4 문제로만 10문항을 채웁니다.
Unit 2 ~ 142 는 그 유닛의 규칙을 문장으로 연습하는 문제를 유닛마다 1문항씩 더합니다.
"""

EXERCISES = {
 # ── Unit 1 · 현재진행 (I am doing) — 책 Exercises 1.1 ~ 1.4 ──────────────
 1: [
  # ── 1.1 (8문항) 아래 동사를 알맞은 형태로 ───────────────────────────
  ("bunpo", "Exercises 1.1 (1/8) — 아래 동사를 알맞은 형태로 (work는 예시)",
   "g2", "\"You ___ hard today.\" \"Yes, I have a lot to do.\"",
   ["'re working", "work", "worked", "have worked"], 0,
   "오늘 하루 열심히 하고 있는 중이라 현재진행 You're working입니다. work는 평소 습관, worked는 끝난 과거입니다."),
  ("bunpo", "Exercises 1.1 (2/8) — 아래 동사를 알맞은 형태로",
   "g1", "I ___ for Christine. Do you know where she is?",
   ["'m looking", "look", "looked", "am look"], 0,
   "지금 크리스틴을 찾고 있는 중이라 현재진행 I'm looking입니다. look은 평소 습관, look 뒤에 -ing가 없으면 틀립니다."),
  ("bunpo", "Exercises 1.1 (3/8) — 아래 동사를 알맞은 형태로",
   "g2", "It ___ dark. Should I turn on the light?",
   ["'s getting", "gets", "got", "is get"], 0,
   "점점 어두워지는 변화라 get의 현재진행 It's getting입니다. gets는 늘 그렇다는 뜻, got은 이미 어두워진 과거입니다."),
  ("bunpo", "Exercises 1.1 (4/8) — 아래 동사를 알맞은 형태로",
   "g1", "They don't have anywhere to live at the moment. They ___ with friends until they find a place.",
   ["'re staying", "stay", "stayed", "are stayed"], 0,
   "at the moment(지금)에 임시로 지내는 중이라 현재진행 are staying입니다. are stayed는 수동태라 틀립니다."),
  ("bunpo", "Exercises 1.1 (5/8) — 아래 동사를 알맞은 형태로",
   "g1", "Things are not so good at work. The company ___ money.",
   ["is losing", "loses", "lost", "is lost"], 0,
   "요즘 회사가 돈을 잃고 있는 중이라 현재진행 is losing입니다. loses는 일반적 사실, is lost는 수동·형용사 표현입니다."),
  ("bunpo", "Exercises 1.1 (6/8) — 아래 동사를 알맞은 형태로",
   "g1", "Do you have an umbrella? It ___ to rain.",
   ["'s starting", "starts", "started", "starting"], 0,
   "지금 막 비가 오기 시작하는 중이라 현재진행 It's starting to rain입니다. starts는 평소 사실, starting만 쓰면 be동사가 빠져 틀립니다."),
  ("bunpo", "Exercises 1.1 (7/8) — 아래 동사를 알맞은 형태로 (빈칸 두 곳)",
   "g1", "You ___ a lot of noise. Can you be quieter? I ___ to concentrate.",
   ["are making · am trying", "make · try", "are making · try", "make · am trying"], 0,
   "지금 소리를 내고 있고 지금 집중하려는 중이라 두 곳 모두 현재진행 are making / am trying입니다."),
  ("bunpo", "Exercises 1.1 (8/8) — 아래 동사를 알맞은 형태로",
   "g1", "Why are all these people here? What ___?",
   ["is happening", "happens", "happened", "is happened"], 0,
   "지금 벌어지고 있는 일을 묻는 현재진행 의문문 What's happening?입니다. happen은 수동태로 쓰지 않습니다."),
  # ── 1.2 (9문항) 괄호 안 동사를 알맞은 형태로 (필요하면 부정형) ─────────
  ("bunpo", "Exercises 1.2 (1/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g1", "Please don't make so much noise. I ___ (try) to work.",
   ["'m trying", "try", "tried", "am try"], 0,
   "지금 이 순간 일하려고 하는 중이라 현재진행 I'm trying입니다. try는 평소·습관, tried는 과거를 말합니다."),
  ("bunpo", "Exercises 1.2 (2/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g1", "Let's go out now. It ___ (rain) any more.",
   ["isn't raining", "doesn't rain", "didn't rain", "isn't rain"], 0,
   "지금 비가 오고 있지 않다는 뜻이라 현재진행 부정 isn't raining입니다. any more는 '더 이상'이라는 뜻입니다."),
  ("bunpo", "Exercises 1.2 (3/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g1", "You can turn off the radio. I ___ (listen) to it.",
   ["'m not listening", "don't listen", "didn't listen", "'m not listen"], 0,
   "지금 듣고 있지 않다는 뜻이라 현재진행 부정 I'm not listening입니다. be동사 뒤에는 반드시 -ing가 옵니다."),
  ("bunpo", "Exercises 1.2 (4/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g1", "Kate called me last night. She's on vacation in Quebec. She ___ (have) a great time and doesn't want to come home.",
   ["'s having", "has", "had", "is have"], 0,
   "휴가 중에 지금 잘 지내고 있다는 뜻이라 현재진행 She's having a great time입니다. have a great time은 '즐거운 시간을 보내다'입니다."),
  ("bunpo", "Exercises 1.2 (5/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g2", "I want to lose weight, so this week I ___ (eat) lunch.",
   ["'m not eating", "don't eat", "didn't eat", "'m not eat"], 0,
   "이번 주 동안 하는 일(요즘의 임시 계획)이라 현재진행 부정 I'm not eating입니다."),
  ("bunpo", "Exercises 1.2 (6/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g1", "Andrew has just started evening classes. He ___ (study) German.",
   ["'s studying", "studies", "studied", "is study"], 0,
   "요즘 저녁 수업에서 독일어를 배우고 있는 중이라 현재진행 He's studying입니다. studies는 평소 습관입니다."),
  ("bunpo", "Exercises 1.2 (7/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g1", "Paul and Sally had an argument. They ___ (speak) to each other.",
   ["aren't speaking", "don't speak", "didn't speak", "aren't speak"], 0,
   "말다툼 뒤라 지금 서로 말하지 않고 있다는 뜻이라 현재진행 부정 aren't speaking입니다."),
  ("bunpo", "Exercises 1.2 (8/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g2", "I ___ (get) tired. I need a break.",
   ["'m getting", "get", "got", "am get"], 0,
   "점점 피곤해지는 중이라 get의 현재진행 I'm getting입니다. get은 '~해지다'라는 변화를 나타냅니다."),
  ("bunpo", "Exercises 1.2 (9/9) — 괄호 안 동사를 알맞은 형태로 (필요하면 부정형)",
   "g2", "Tim ___ (work) this week. He has a week off.",
   ["isn't working", "doesn't work", "didn't work", "isn't work"], 0,
   "this week(이번 주)는 근래의 일이라 현재진행 부정 isn't working입니다. 휴가 중이라 이번 주는 일하지 않습니다."),
  # ── 1.3 (대화 1·2의 모든 빈칸 8개) ────────────────────────────────
  ("bunsho", "Exercises 1.3 (1/8) — 대화 1 · 괄호 안 단어로",
   "g2", "A: I saw Brian a few days ago.  B: Oh, did you? ___ these days? (what / he / do)",
   ["What's he doing", "What does he do", "What did he do", "What is he do"], 0,
   "요즘 하고 있는 일을 묻는 현재진행 의문문 What's he doing?입니다. What does he do?는 직업을 묻는 평소의 일입니다."),
  ("bunsho", "Exercises 1.3 (2/8) — 대화 1 · 괄호 안 단어로",
   "g1", "A: He's in college now.  B: ___? (what / he / study)",
   ["What's he studying", "What he studying", "What does he studying", "What is he study"], 0,
   "지금 대학에서 무엇을 공부하고 있는지 묻는 현재진행 의문문 What's he studying?입니다. 의문사 뒤에 be동사가 옵니다."),
  ("bunsho", "Exercises 1.3 (3/8) — 대화 1 · 괄호 안 단어로",
   "g1", "A: Psychology.  B: ___ it? (he / enjoy)",
   ["Is he enjoying", "Does he enjoy", "He is enjoying", "Does he enjoying"], 0,
   "지금 그 과목을 즐기고 있는지 묻는 현재진행 의문문 Is he enjoying it?입니다. be동사를 문장 앞으로 보냅니다."),
  ("bunsho", "Exercises 1.3 (4/8) — 대화 1 · 괄호 안 단어로",
   "g1", "A: Yes, he says ___ a lot. (he / learn)",
   ["he's learning", "he learns", "he learned", "he is learn"], 0,
   "지금 많이 배우고 있다는 뜻이라 현재진행 he's learning입니다. says 뒤에 이어지는 말이므로 평서문 어순입니다."),
  ("bunsho", "Exercises 1.3 (5/8) — 대화 2 · 괄호 안 단어로",
   "g1", "A: Hi, Liz. How ___? (your new job / go)",
   ["is your new job going", "does your new job go", "your new job is going", "is your new job go"], 0,
   "요즘 새 직장이 어떻게 되어 가는지 묻는 현재진행 의문문 How is your new job going?입니다. How 뒤에 be동사+주어 순서입니다."),
  ("bunsho", "Exercises 1.3 (6/8) — 대화 2 · 괄호 안 단어로",
   "g2", "B: Not bad. It wasn't so good at first, but ___ better now. (it / get)",
   ["it's getting", "it gets", "it got", "it is get"], 0,
   "지금 점점 나아지고 있는 변화라 it's getting better입니다. now와 함께 쓰인 현재진행입니다."),
  ("bunsho", "Exercises 1.3 (7/8) — 대화 2 · 괄호 안 단어로",
   "g1", "A: What about Jonathan? Is he OK?  B: Yes, but ___ his work at the moment. (he / not / enjoy)",
   ["he isn't enjoying", "he doesn't enjoy", "he didn't enjoy", "he isn't enjoy"], 0,
   "at the moment(지금)라서 지금 즐기지 못하고 있다는 현재진행 부정 he isn't enjoying입니다."),
  ("bunsho", "Exercises 1.3 (8/8) — 대화 2 · 괄호 안 단어로",
   "g2", "B: He's been in the same job for a long time, and ___ to get bored with it. (he / begin)",
   ["he's beginning", "he begins", "he began", "he is begin"], 0,
   "같은 일을 오래 해서 이제 지겨워지기 시작하고 있다는 뜻이라 현재진행 he's beginning입니다."),
  # ── 1.4 (5문항) begin · change · get · increase · rise ─────────────
  ("bunpo", "Exercises 1.4 (1/5) — begin · change · get · increase · rise 중 알맞은 동사로 (increase는 예시)",
   "g2", "The population of the world ___ very fast.",
   ["is increasing", "increases", "increased", "is increased"], 0,
   "요즘 계속 늘고 있는 변화라 increase의 현재진행 is increasing입니다. increases는 일반적 사실, is increased는 수동태입니다."),
  ("bunpo", "Exercises 1.4 (2/5) — begin · change · get · increase · rise 중 알맞은 동사로",
   "g2", "The world ___. Things never stay the same.",
   ["is changing", "changes", "changed", "is changed"], 0,
   "세상이 계속 변하고 있는 중이라 change의 현재진행 is changing입니다. is changed는 '바뀌어진다'는 수동태입니다."),
  ("bunpo", "Exercises 1.4 (3/5) — begin · change · get · increase · rise 중 알맞은 동사로",
   "g2", "The situation is already bad and it ___ worse.",
   ["is getting", "gets", "got", "is got"], 0,
   "상황이 점점 더 나빠지고 있는 변화라 get의 현재진행 is getting입니다. gets는 늘 그렇다는 뜻입니다."),
  ("bunpo", "Exercises 1.4 (4/5) — begin · change · get · increase · rise 중 알맞은 동사로",
   "g2", "The cost of living ___. Every year things are more expensive.",
   ["is rising", "rises", "rose", "is rise"], 0,
   "생활비가 계속 오르고 있는 변화라 rise의 현재진행 is rising입니다. rise는 자동사라 수동태로 쓰지 않습니다."),
  ("bunpo", "Exercises 1.4 (5/5) — begin · change · get · increase · rise 중 알맞은 동사로",
   "g2", "The weather ___ to improve. The rain has stopped, and the wind isn't as strong.",
   ["is beginning", "begins", "began", "is begin"], 0,
   "날씨가 나아지기 시작하고 있는 중이라 begin의 현재진행 is beginning입니다. begin to improve는 '나아지기 시작하다'입니다."),
 ],

 # ── Unit 2 · 단순현재 (I do) ────────────────────────────────────────────
 2: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "She ___ at a hospital near my house.",
   ["works", "work", "is working", "worked"], 0,
   "평소 다니는 직장을 말하므로 단순현재 works입니다. 주어가 3인칭 단수라 -s를 붙입니다."),
 ],

 # ── Unit 3 · 현재진행과 단순현재 1 ──────────────────────────────────────
 3: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "Don't turn off the light. I ___ my homework.",
   ["'m doing", "do", "did", "have done"], 0,
   "지금 하고 있는 중이라 현재진행 I'm doing입니다. do는 평소 습관이라 이 상황에 맞지 않습니다."),
 ],

 # ── Unit 4 · 현재진행과 단순현재 2 ──────────────────────────────────────
 4: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "I ___ what you mean, but I don't agree with you.",
   ["know", "am knowing", "have known", "knowing"], 0,
   "know는 상태를 나타내는 동사라 -ing로 쓰지 않습니다. 지금 알고 있는 것도 단순현재 know입니다."),
 ],

 # ── Unit 5 · 단순과거 (I did) ───────────────────────────────────────────
 5: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I ___ my keys yesterday, but I found them later.",
   ["lost", "lose", "have lost", "was losing"], 0,
   "yesterday처럼 끝난 과거 시점이 있으므로 단순과거 lost입니다."),
 ],

 # ── Unit 6 · 과거진행 (I was doing) ─────────────────────────────────────
 6: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g1", "A: What ___ at eight o'clock last night?  B: I was watching TV.",
   ["were you doing", "did you do", "have you done", "do you do"], 0,
   "그 시각에 하고 있던 일을 묻는 과거진행 의문문 were you doing입니다."),
 ],

 # ── Unit 7 · 현재완료 (I have done) ─────────────────────────────────────
 7: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g1", "A: ___ your homework yet?  B: Yes, I've just finished it.",
   ["Have you finished", "Did you finish", "Do you finish", "Are you finishing"], 0,
   "yet은 현재완료와 함께 씁니다. 지금까지 끝냈는지를 묻는 Have you finished입니다."),
 ],

 # ── Unit 8 · 현재완료와 과거 1 ──────────────────────────────────────────
 8: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "She ___ this film three times. She loves it.",
   ["has seen", "saw", "sees", "is seeing"], 0,
   "지금까지 세 번 본 경험은 현재완료 has seen입니다. saw는 끝난 시점(yesterday, last year)과 함께 씁니다."),
 ],

 # ── Unit 9 · 현재완료와 과거 2 ──────────────────────────────────────────
 9: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g2", "A: I've just seen Tom.  B: Oh, ___ him?",
   ["where did you see", "where have you seen", "where do you see", "where were you seeing"], 0,
   "소식(I've seen Tom)을 들은 뒤 구체적인 때를 물을 때는 단순과거 Where did you see him?입니다."),
 ],

 # ── Unit 10 · 현재완료 진행 (I have been doing) ─────────────────────────
 10: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I ___ for you for half an hour. Where have you been?",
   ["'ve been waiting", "wait", "'m waiting", "waited"], 0,
   "반 시간 전부터 지금까지 계속 기다려 온 일이라 현재완료 진행 I've been waiting입니다."),
 ],

 # ── Unit 11 · 현재완료 진행과 현재완료 ──────────────────────────────────
 11: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "Your eyes are red. ___ ?",
   ["Have you been crying", "Have you cried", "Do you cry", "Are you crying"], 0,
   "방금 전까지 울고 있었던 흔적이 눈에 보일 때는 현재완료 진행 Have you been crying?입니다."),
 ],

 # ── Unit 12 · How long have you (been) ...? ─────────────────────────────
 12: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g2", "A: How long ___ married?  B: Since 2019.",
   ["have you been", "are you", "were you", "do you be"], 0,
   "얼마나 오래 그 상태인지 묻는 How long have you been ...?입니다. since 2019처럼 시작점을 답합니다."),
 ],

 # ── Unit 13 · for와 since · When?과 How long? ───────────────────────────
 13: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "I've known her ___ we were at school together.",
   ["since", "for", "during", "from"], 0,
   "since 뒤에는 시작점(절)이 옵니다. for는 five years처럼 기간을 나타내는 말과 함께 씁니다."),
 ],

 # ── Unit 14 · 과거완료 (I had done) ─────────────────────────────────────
 14: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I ___ her before, so I recognized her immediately.",
   ["had met", "met", "have met", "was meeting"], 0,
   "과거(recognized)보다 더 이전에 만난 일이라 과거완료 had met입니다."),
 ],

 # ── Unit 15 · 과거완료 진행 (I had been doing) ──────────────────────────
 15: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "She ___ for two hours when the phone rang.",
   ["had been studying", "studied", "has been studying", "was studying"], 0,
   "전화가 울린 때까지 두 시간째 이어지던 일이라 과거완료 진행 had been studying입니다."),
 ],

 # ── Unit 16 · have와 have got ───────────────────────────────────────────
 16: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "She ___ two brothers and one sister.",
   ["'s got", "'ve got", "got", "is having"], 0,
   "3인칭 단수 she에는 has got(= 's got)을 씁니다. 've got은 I/we/you/they에 씁니다."),
 ],

 # ── Unit 17 · used to (do) ──────────────────────────────────────────────
 17: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I ___ like coffee, but now I drink it every day.",
   ["didn't use to", "didn't used to", "wasn't used to", "don't use to"], 0,
   "used to의 부정은 didn't use to입니다. didn't 뒤에는 use to(원형)가 옵니다."),
 ],

 # ── Unit 18 · 미래 의미를 가진 현재시제 ─────────────────────────────────
 18: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "We'll start the meeting as soon as everyone ___ here.",
   ["gets", "will get", "got", "is getting"], 0,
   "as soon as 뒤에서 미래의 일을 말할 때는 현재시제를 씁니다. will은 쓰지 않습니다."),
 ],

 # ── Unit 19 · (I'm) going to (do) ───────────────────────────────────────
 19: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g2", "A: Why did you buy so much paint?  B: I ___ the living room.",
   ["'m going to paint", "paint", "'ll paint", "painted"], 0,
   "페인트를 미리 산 것을 보니 이미 마음먹은 계획이라 be going to입니다. 즉석 결정이면 I'll paint입니다."),
 ],

 # ── Unit 20 · will 1 ────────────────────────────────────────────────────
 20: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g1", "A: I can't open this jar.  B: ___ it for you.",
   ["I'll open", "I'm opening", "I open", "I've opened"], 0,
   "그 자리에서 나서서 하겠다고 할 때는 will(I'll)을 씁니다."),
 ],

 # ── Unit 21 · will 2 ────────────────────────────────────────────────────
 21: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I think the weather ___ better tomorrow.",
   ["will be", "is being", "was", "would be"], 0,
   "I think와 함께 미래를 예측할 때는 will을 씁니다."),
 ],

 # ── Unit 22 · I will과 I'm going to ─────────────────────────────────────
 22: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g1", "A: Have you decided?  B: Yes, ___ sell my car.",
   ["I'm going to", "I'll", "I'd", "I've"], 0,
   "말하기 전에 이미 결정해 둔 일이라 be going to를 씁니다. will은 말하는 순간 정한 일에 씁니다."),
 ],

 # ── Unit 23 · will be doing과 will have done ────────────────────────────
 23: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "By next June, she ___ here for ten years.",
   ["will have worked", "will be working", "will work", "has worked"], 0,
   "by + 미래 시점까지 완료되는 일은 will have + 과거분사입니다."),
 ],

 # ── Unit 24 · when I do / when I've done · when과 if ────────────────────
 24: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "___ you don't hurry, we'll miss the train.",
   ["If", "When", "Unless", "Even"], 0,
   "'~하지 않으면'은 If you don't hurry입니다. Unless 뒤에는 긍정문이 와서 '~하지 않는 한'을 만듭니다."),
 ],

 # ── Unit 25 · can, could, (be) able to ──────────────────────────────────
 25: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "I'd love ___ speak Japanese fluently.",
   ["to be able to", "can", "to can", "be able to"], 0,
   "조동사(would) 뒤에서는 can 대신 to be able to를 씁니다."),
 ],

 # ── Unit 26 · could (do)와 could have (done) ────────────────────────────
 26: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g2", "A: Why didn't you come to the party?  B: I ___ , but I was too tired.",
   ["could have", "could", "can", "would"], 0,
   "하지 않은 일에 대한 아쉬움은 could have + 과거분사입니다."),
 ],

 # ── Unit 27 · must (You must be tired 등) ───────────────────────────────
 27: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "You've been travelling all day. You ___ exhausted.",
   ["must be", "must have been", "can be", "should be"], 0,
   "지금 그럴 것이라는 강한 추측은 must be입니다. must have been은 과거의 일을 추측할 때 씁니다."),
 ],

 # ── Unit 28 · may와 might 1 ─────────────────────────────────────────────
 28: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g1", "A: Where's Anna?  B: She ___ in the garden. I'm not sure.",
   ["might be", "must be", "can be", "should be"], 0,
   "확실하지 않은 가능성은 may/might입니다. must be는 거의 확실할 때 씁니다."),
 ],

 # ── Unit 29 · may와 might 2 ─────────────────────────────────────────────
 29: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g1", "A: ___ I borrow your pen for a moment?  B: Sure, here you are.",
   ["May", "Do", "Will", "Should"], 0,
   "격식 있게 허락을 구할 때는 May I ...?를 씁니다."),
 ],

 # ── Unit 30 · have to와 must ────────────────────────────────────────────
 30: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "You ___ pay now. You can pay later if you prefer.",
   ["don't have to", "mustn't", "shouldn't", "can't"], 0,
   "하지 않아도 된다는 don't have to입니다. mustn't는 '하면 안 된다'는 금지입니다."),
 ],

 # ── Unit 31 · should ────────────────────────────────────────────────────
 31: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g1", "A: I've lost my passport.  B: You ___ the police.",
   ["should tell", "shouldn't tell", "mustn't tell", "don't have to tell"], 0,
   "상대에게 조언할 때는 should를 씁니다."),
 ],

 # ── Unit 32 · I suggest you do ──────────────────────────────────────────
 32: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "The doctor recommended that she ___ more water.",
   ["drink", "drinks", "drank", "to drink"], 0,
   "suggest/recommend that + 주어 + 동사원형(가정법 현재)입니다. 주어가 she여도 drink를 씁니다."),
 ],

 # ── Unit 33 · had better · It's time ... ────────────────────────────────
 33: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "We'd better ___ now, or we'll be late for the film.",
   ["leave", "to leave", "leaving", "left"], 0,
   "had better 뒤에는 동사원형이 옵니다."),
 ],

 # ── Unit 34 · would ─────────────────────────────────────────────────────
 34: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "___ you mind if I opened the window?",
   ["Would", "Will", "Do", "Should"], 0,
   "공손하게 양해를 구할 때는 Would you mind ...?를 씁니다."),
 ],

 # ── Unit 35 · Can / Could / Would you ...? ──────────────────────────────
 35: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g2", "___ I help you with those bags?",
   ["Can", "Do", "Am", "Should"], 0,
   "도와주겠다고 제안할 때는 Can I ...?를 씁니다."),
 ],

 # ── Unit 36 · If I do ... 와 If I did ... ───────────────────────────────
 36: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "If I ___ you, I'd take the job.",
   ["were", "am", "will be", "had been"], 0,
   "현실과 다른 가정은 If + 과거(were) + would입니다."),
 ],

 # ── Unit 37 · If I knew ... I wish I knew ... ───────────────────────────
 37: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "I wish I ___ more free time.",
   ["had", "have", "will have", "am having"], 0,
   "지금 사실의 반대를 바랄 때는 I wish + 과거형입니다."),
 ],

 # ── Unit 38 · If I had known ... I wish I had known ... ─────────────────
 38: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I ___ harder if I had known about the exam.",
   ["would have studied", "studied", "would study", "had studied"], 0,
   "과거 사실의 반대는 If + had p.p. / would have p.p.로 씁니다."),
 ],

 # ── Unit 39 · wish ──────────────────────────────────────────────────────
 39: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I wish he ___ so loudly. I can't concentrate.",
   ["wouldn't talk", "doesn't talk", "won't talk", "hadn't talked"], 0,
   "상대의 행동이 바뀌기를 바랄 때는 wish + would(n't) + 동사원형입니다."),
 ],

 # ── Unit 40 · 수동태 1 (is done / was done) ─────────────────────────────
 40: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "My bike ___ last week, and it's still at the shop.",
   ["was repaired", "repaired", "is repairing", "has repaired"], 0,
   "자전거는 고쳐지는 쪽이므로 수동태 was repaired입니다."),
 ],

 # ── Unit 41 · 수동태 2 (be done / been done / being done) ────────────────
 41: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "The problem ___ as soon as possible.",
   ["must be solved", "must solve", "must be solving", "must solved"], 0,
   "조동사 뒤의 수동태는 must be + 과거분사입니다. 문제는 풀리는 쪽입니다."),
 ],

 # ── Unit 42 · 수동태 3 ──────────────────────────────────────────────────
 42: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "He ___ a job at the bank, but he turned it down.",
   ["was offered", "offered", "has offered", "is offering"], 0,
   "그가 제안을 받은 쪽이므로 수동태 was offered입니다."),
 ],

 # ── Unit 43 · It is said that ... / be supposed to ... ──────────────────
 43: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "You ___ smoke in this building. It's against the rules.",
   ["aren't supposed to", "don't suppose to", "aren't supposing to", "not supposed to"], 0,
   "be supposed to의 부정은 aren't supposed to입니다. '~하기로 되어 있지 않다'는 뜻입니다."),
 ],

 # ── Unit 44 · have / get something done ─────────────────────────────────
 44: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I need to ___ my watch repaired.",
   ["have", "do", "make", "let"], 0,
   "남에게 맡겨 고치게 하는 것은 have something done입니다."),
 ],

 # ── Unit 45 · 간접화법 1 (He said that ...) ─────────────────────────────
 45: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "He said he ___ finish the report by Friday.",
   ["would", "will", "is", "has"], 0,
   "said 다음에는 시제를 한 칸 뒤로 물려 will → would로 씁니다."),
 ],

 # ── Unit 46 · 간접화법 2 ────────────────────────────────────────────────
 46: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "He asked me ___ the meeting started.",
   ["what time", "what time did", "when did", "that"], 0,
   "간접의문문은 의문사 + 주어 + 동사 어순입니다. did를 다시 쓰지 않습니다."),
 ],

 # ── Unit 47 · 의문문 1 ──────────────────────────────────────────────────
 47: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ happened to your car?",
   ["What", "What did", "Who", "Which"], 0,
   "의문사가 주어이면 did 없이 What happened ...?로 씁니다."),
  ],

 # ── Unit 48 · 의문문 2 (Do you know where ...?) ─────────────────────────
 48: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "Do you know how far ___ from here to the station?",
   ["it is", "is it", "does it", "it does"], 0,
   "간접의문문은 의문사 + 주어 + 동사 어순입니다. how far it is가 맞습니다."),
 ],

 # ── Unit 49 · 조동사 (I think so / I hope so 등) ─────────────────────────
 49: [
  ("bunsho", "대화가 자연스러운 것을 고르세요",
   "g2", "A: I've seen this film.  B: So ___ I.",
   ["have", "do", "am", "did"], 0,
   "앞말이 현재완료이므로 So have I로 받습니다."),
 ],

 # ── Unit 50 · 부가의문문 (do you? isn't it? 등) ─────────────────────────
 50: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "It's a lovely day, ___ it?",
   ["isn't", "is", "doesn't", "wasn't"], 0,
   "긍정문 뒤에는 부정 부가의문문 isn't it?을 씁니다."),
 ],

 # ── Unit 51 · 동사 + -ing ───────────────────────────────────────────────
 51: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "I enjoy ___ to music while I cook.",
   ["listening", "to listen", "listen", "listened"], 0,
   "enjoy 뒤에는 -ing가 옵니다."),
 ],

 # ── Unit 52 · 동사 + to ... ─────────────────────────────────────────────
 52: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "They hope ___ a house next year.",
   ["to buy", "buying", "buy", "bought"], 0,
   "hope 뒤에는 to부정사가 옵니다."),
 ],

 # ── Unit 53 · 동사(+목적어) + to ... ────────────────────────────────────
 53: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "My parents encouraged me ___ abroad.",
   ["to study", "study", "studying", "that study"], 0,
   "encourage + 목적어 + to부정사입니다."),
 ],

 # ── Unit 54 · 동사 + -ing 또는 to 1 ─────────────────────────────────────
 54: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "He remembered ___ the letter, so he knew exactly what it said.",
   ["reading", "to read", "read", "reads"], 0,
   "이미 한 일을 기억하는 것은 remember + -ing입니다. remember to do는 앞으로 할 일을 잊지 않고 하는 것입니다."),
 ],

 # ── Unit 55 · 동사 + -ing 또는 to 2 ─────────────────────────────────────
 55: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "The plants need ___ . They look dry.",
   ["watering", "to water", "water", "watered"], 0,
   "need + -ing는 '물을 줘야 할 필요가 있다'(수동 뜻)입니다. 내가 주는 일은 need to water입니다."),
 ],

 # ── Unit 56 · 동사 + -ing 또는 to 3 ─────────────────────────────────────
 56: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "I'd prefer ___ home tonight rather than go out.",
   ["to stay", "staying", "stay", "stayed"], 0,
   "would prefer 뒤에는 to부정사가 옵니다."),
 ],

 # ── Unit 57 · prefer와 would rather ─────────────────────────────────────
 57: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "I'd rather ___ home tonight than go out.",
   ["stay", "to stay", "staying", "stayed"], 0,
   "would rather 뒤에는 동사원형이 옵니다."),
 ],

 # ── Unit 58 · 전치사 + -ing ─────────────────────────────────────────────
 58: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "Thank you for ___ me with the move.",
   ["helping", "help", "to help", "helped"], 0,
   "전치사 for 뒤에는 -ing가 옵니다."),
 ],

 # ── Unit 59 · be / get used to something ────────────────────────────────
 59: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "She's used to ___ in a noisy office.",
   ["working", "work", "worked", "be working"], 0,
   "be used to + -ing는 '~에 익숙하다'입니다. used to + 동사원형(예전 습관)과 구별합니다."),
 ],

 # ── Unit 60 · 동사 + 전치사 + -ing ──────────────────────────────────────
 60: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "I'm thinking of ___ a new laptop.",
   ["buying", "buy", "to buy", "bought"], 0,
   "think of 뒤에는 -ing가 옵니다. '~할까 생각 중이다'라는 뜻입니다."),
 ],

 # ── Unit 61 · -ing를 사용하는 구문들 ────────────────────────────────────
 61: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "It's no use ___ about it now.",
   ["complaining", "complain", "to complain", "complained"], 0,
   "It's no use + -ing는 '~해 봐야 소용없다'입니다."),
 ],

 # ── Unit 62 · to ..., for ..., so that ... (목적) ───────────────────────
 62: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "I left a note ___ she wouldn't worry.",
   ["so that", "because", "in order to", "though"], 0,
   "뒤에 절이 오는 목적 표현은 so that입니다. in order to 뒤에는 동사원형이 옵니다."),
 ],

 # ── Unit 63 · 형용사 + to ... ───────────────────────────────────────────
 63: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "He was happy ___ his old friend again.",
   ["to see", "seeing", "see", "saw"], 0,
   "감정을 나타내는 형용사 뒤에 to부정사를 써서 '~해서 기쁘다'를 말합니다."),
 ],

 # ── Unit 64 · to ... (afraid to do)와 전치사 + -ing ─────────────────────
 64: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "I was interested ___ that she had moved to Busan.",
   ["to hear", "hearing", "hear", "heard"], 0,
   "소식을 들었을 때의 관심은 interested to hear입니다. 분야에 대한 관심은 interested in -ing입니다."),
 ],

 # ── Unit 65 · see somebody do와 see somebody doing ──────────────────────
 65: [
  ("bunsho", "어법상 바른 문장을 고르세요",
   "g1", "다음 중 어법상 바른 문장은?",
   ["She heard him sing a song.", "She heard him to sing a song.", "She heard him sang a song.", "She heard him sings a song."], 0,
   "hear + 목적어 + 동사원형(처음부터 끝까지 들은 일)입니다. to를 붙이거나 과거형·3인칭형을 쓰지 않습니다."),
 ],

 # ── Unit 66 · -ing구문 (Feeling tired, I went to bed early) ─────────────
 66: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "___ by the noise, I couldn't sleep.",
   ["Disturbed", "Disturbing", "Disturb", "To disturb"], 0,
   "주어 I가 시끄러움에 방해를 받은 쪽이라 과거분사 Disturbed로 시작하는 분사구문입니다."),
 ],

 # ── Unit 67 · 셀 수 있는 명사와 셀 수 없는 명사 1 ──────────────────────
 67: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "She gave me some useful ___ about the course.",
   ["advice", "advices", "an advice", "the advices"], 0,
   "advice는 셀 수 없는 명사라 -s나 a/an을 붙이지 않습니다."),
 ],

 # ── Unit 68 · 셀 수 있는 명사와 셀 수 없는 명사 2 ──────────────────────
 68: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "She wrote her number on ___ paper.",
   ["a piece of", "a", "many", "a few"], 0,
   "셀 수 없는 명사 paper의 양은 a piece of paper로 셉니다."),
 ],

 # ── Unit 69 · a/an, some과 함께 쓰이는 셀 수 있는 명사 ──────────────────
 69: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "I bought ___ umbrella yesterday because it was raining.",
   ["an", "a", "some", "the"], 0,
   "umbrella는 모음 소리로 시작해 an을 씁니다."),
 ],

 # ── Unit 70 · a/an과 the ────────────────────────────────────────────────
 70: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "She has a dog and a cat. ___ dog is very friendly.",
   ["The", "A", "Some", "Any"], 0,
   "이미 말한 dog를 다시 가리키므로 the를 씁니다."),
 ],

 # ── Unit 71 · the 1 ─────────────────────────────────────────────────────
 71: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "He is ___ tallest boy in our class.",
   ["the", "a", "an", "some"], 0,
   "최상급 앞에는 the를 씁니다."),
 ],

 # ── Unit 72 · the 2 (school / the school 등) ────────────────────────────
 72: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "My father is still ___ work. He'll be home at seven.",
   ["at", "in", "on", "to"], 0,
   "at work는 '일하러 나가 있다'는 굳어진 표현입니다. the를 쓰지 않습니다."),
 ],

 # ── Unit 73 · the 3 (children / the children) ───────────────────────────
 73: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ rich should pay more tax.",
   ["The", "A", "Some", "Any"], 0,
   "the + 형용사는 '~한 사람들'이라는 집단을 나타냅니다."),
 ],

 # ── Unit 74 · the 4 (the giraffe / the telephone 등) ────────────────────
 74: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "I usually listen to ___ radio in the morning.",
   ["the", "a", "an", "some"], 0,
   "listen to the radio는 굳어진 표현이라 the를 씁니다."),
 ],

 # ── Unit 75 · the를 쓰는 이름들, 쓰지 않는 이름들 1 ─────────────────────
 75: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "They went hiking in ___ Alps last summer.",
   ["the", "a", "an", "some"], 0,
   "산맥 이름에는 the를 붙입니다: the Alps. 도시·나라·대륙에는 붙이지 않습니다."),
 ],

 # ── Unit 76 · the를 쓰는 이름들, 쓰지 않는 이름들 2 ─────────────────────
 76: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "I read about it in ___ Times.",
   ["the", "a", "an", "some"], 0,
   "신문 이름에는 the를 붙입니다: the Times. 역·공항·대학 이름에는 붙이지 않습니다."),
 ],

 # ── Unit 77 · 단수와 복수 ───────────────────────────────────────────────
 77: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "The police ___ looking for the missing man.",
   ["are", "is", "was", "has"], 0,
   "police는 항상 복수로 취급해 are를 씁니다."),
 ],

 # ── Unit 78 · 명사 + 명사 ───────────────────────────────────────────────
 78: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "We took a ___ walk along the beach.",
   ["ten-minute", "ten-minutes", "ten minute", "ten minutes"], 0,
   "숫자 + 명사가 형용사처럼 쓰이면 단수로 ten-minute처럼 하이픈을 붙입니다."),
 ],

 # ── Unit 79 · -'s와 of ... ─────────────────────────────────────────────
 79: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "That's my ___ bag.",
   ["sister's", "sisters", "sister", "sister of"], 0,
   "사람의 것은 's를 붙여 sister's bag으로 씁니다."),
 ],

 # ── Unit 80 · myself / yourself / themselves 등 ─────────────────────────
 80: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "We enjoyed ___ at the party.",
   ["ourselves", "ourself", "us", "our"], 0,
   "주어 We가 자기 자신을 가리키므로 재귀대명사 ourselves를 씁니다."),
 ],

 # ── Unit 81 · a friend of mine / my own house / by myself ────────────────
 81: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "She's a colleague of ___ .",
   ["my brother's", "my brother", "mine brother", "brother of mine"], 0,
   "사람의 '~의 하나'는 a colleague of my brother's처럼 of + 소유격으로 씁니다."),
 ],

 # ── Unit 82 · There ... 와 It ... ───────────────────────────────────────
 82: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "___ is a lot of traffic today.",
   ["There", "It", "That", "This"], 0,
   "무언가가 있다는 존재를 말할 때는 There is ...로 시작합니다."),
 ],

 # ── Unit 83 · some과 any ────────────────────────────────────────────────
 83: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "Would you like ___ tea?",
   ["some", "any", "a", "many"], 0,
   "권유·제안의 의문문에는 some을 씁니다. 단순히 있는지 묻는 의문문에는 any를 씁니다."),
 ],

 # ── Unit 84 · no / none / any · nothing / nobody 등 ─────────────────────
 84: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ of the students passed the exam.",
   ["None", "No", "Nothing", "Nobody"], 0,
   "of 앞에서는 no 대신 none을 씁니다. None of the students ...로 '아무도 ~하지 않았다'입니다."),
 ],

 # ── Unit 85 · much, many, little, few, a lot, plenty ────────────────────
 85: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "We have ___ time before the train leaves, so let's have coffee.",
   ["plenty of", "few", "many", "a few"], 0,
   "시간이 충분히 있다는 뜻이라 plenty of를 씁니다. few·many는 셀 수 있는 명사와 씁니다."),
 ],

 # ── Unit 86 · all / all of · most / most of · no / none of ──────────────
 86: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ shops close at nine on weekdays.",
   ["Most", "Most of", "The most", "Almost"], 0,
   "일반적으로 '대부분의 가게'는 Most shops처럼 of 없이 씁니다. Most of는 정해진 범위(the shops)에 씁니다."),
 ],

 # ── Unit 87 · both / neither / either ───────────────────────────────────
 87: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "Neither of the two plans ___ possible.",
   ["is", "are", "were", "be"], 0,
   "neither of + 복수명사는 단수 동사 is로 받습니다."),
 ],

 # ── Unit 88 · all, every, whole ─────────────────────────────────────────
 88: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "She spent ___ day at the beach.",
   ["the whole", "whole the", "all", "every"], 0,
   "the whole + 단수명사로 '그날 하루 전체'를 말합니다."),
 ],

 # ── Unit 89 · each와 every ──────────────────────────────────────────────
 89: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "___ of the two plans is possible.",
   ["Each", "Every", "All", "Both"], 0,
   "둘을 하나씩 따로 보는 each는 each of the two로 씁니다. every는 of와 함께 쓰지 않습니다."),
 ],

 # ── Unit 90 · 관계사절 1 (who / that / which) ───────────────────────────
 90: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "I have a friend ___ speaks five languages.",
   ["who", "which", "whose", "where"], 0,
   "사람을 꾸미는 주격 관계대명사는 who입니다."),
 ],

 # ── Unit 91 · 관계사절 2 (사용과 생략) ──────────────────────────────────
 91: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "I'll never forget the day ___ we first met.",
   ["when", "where", "which", "who"], 0,
   "시간을 나타내는 선행사 the day 뒤에는 관계부사 when을 씁니다."),
 ],

 # ── Unit 92 · 관계사절 3 (whose / whom / where) ─────────────────────────
 92: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "The writer ___ books I love lives in Busan.",
   ["whose", "who", "whom", "which"], 0,
   "'그 작가의 책'이라는 소유 관계를 잇는 whose입니다."),
 ],

 # ── Unit 93 · 관계사절 4 (추가정보절 1) ─────────────────────────────────
 93: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "My car, ___ I bought last year, broke down again.",
   ["which", "that", "who", "where"], 0,
   "쉼표로 덧붙이는 추가 정보절에는 that을 쓰지 않고 which를 씁니다."),
 ],

 # ── Unit 94 · 관계사절 5 (추가정보절 2) ─────────────────────────────────
 94: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "The house ___ which they live is very old.",
   ["in", "on", "at", "to"], 0,
   "live in the house이므로 전치사 in을 which 앞에 둡니다: the house in which they live."),
 ],

 # ── Unit 95 · -ing와 -ed구문 ────────────────────────────────────────────
 95: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "The girl ___ the piano is my cousin.",
   ["playing", "played", "play", "to play"], 0,
   "지금 피아노를 치고 있는 소녀는 현재분사 playing으로 꾸밉니다."),
 ],

 # ── Unit 96 · -ing와 -ed로 끝나는 형용사 ────────────────────────────────
 96: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "The children were ___ about the trip.",
   ["excited", "exciting", "excite", "excitement"], 0,
   "아이들이 느낀 감정은 -ed형 excited입니다. exciting은 감정을 일으키는 대상에 씁니다."),
 ],

 # ── Unit 97 · 형용사 (순서 · 감각동사) ──────────────────────────────────
 97: [
  ("bunsho", "가장 자연스러운 어순은?",
   "g1", "He bought a ___ jacket.",
   ["nice black leather", "black nice leather", "leather black nice", "nice leather black"], 0,
   "형용사 순서는 의견(nice) → 색(black) → 재질(leather)입니다."),
 ],

 # ── Unit 98 · 형용사와 부사 1 (quick / quickly) ─────────────────────────
 98: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g2", "The train moved ___ through the tunnel.",
   ["slowly", "slow", "slowness", "slower"], 0,
   "동사 moved를 꾸미는 것은 부사 slowly입니다."),
 ],

 # ── Unit 99 · 형용사와 부사 2 (well / fast / late / hard) ───────────────
 99: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "He works very ___ . He never takes a break.",
   ["hard", "hardly", "harder", "hardness"], 0,
   "열심히 일한다는 뜻은 hard입니다. hardly는 '거의 ~하지 않다'입니다."),
 ],

 # ── Unit 100 · so와 such ────────────────────────────────────────────────
 100: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "It was ___ a beautiful day that we went for a walk.",
   ["such", "so", "very", "too"], 0,
   "(a) 형용사 + 명사 앞에는 such를 씁니다: such a beautiful day."),
 ],

 # ── Unit 101 · enough와 too ─────────────────────────────────────────────
 101: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "There aren't ___ chairs for everyone.",
   ["enough", "too", "very", "much"], 0,
   "명사 앞에서는 형용사 없이 enough chairs로 씁니다."),
 ],

 # ── Unit 102 · 비교급 1 ─────────────────────────────────────────────────
 102: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "The weather today is ___ than yesterday.",
   ["worse", "badder", "more bad", "worst"], 0,
   "bad의 비교급은 불규칙형 worse입니다."),
 ],

 # ── Unit 103 · 비교급 2 ─────────────────────────────────────────────────
 103: [
  ("bunpo", "빈칸에 알맞은 표현을 고르세요",
   "g2", "Prices are going up and up. Things are getting ___ .",
   ["more and more expensive", "more expensive and more", "expensive more and more", "the more expensive"], 0,
   "'점점 더 ~해진다'는 비교급 + and + 비교급입니다: more and more expensive."),
 ],

 # ── Unit 104 · 비교급 3 (as ... as / than) ──────────────────────────────
 104: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "Your bag is twice ___ heavy as mine.",
   ["as", "than", "more", "so"], 0,
   "배수(twice)는 as ... as 사이에 넣습니다: twice as heavy as mine."),
 ],

 # ── Unit 105 · 최상급 ───────────────────────────────────────────────────
 105: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "This is ___ film I've ever seen.",
   ["the best", "best", "the better", "better"], 0,
   "최상급 앞에는 the를 붙입니다: the best film I've ever seen."),
 ],

 # ── Unit 106 · 어순 1 ───────────────────────────────────────────────────
 106: [
  ("bunsho", "가장 자연스러운 어순은?",
   "g1", "다음 중 장소와 시간의 순서가 바른 문장은?",
   ["I bought a book at the shop yesterday.", "I bought at the shop a book yesterday.", "Yesterday I bought at the shop a book.", "I at the shop bought a book yesterday."], 0,
   "영어 어순은 동사 + 목적어 + 장소 + 시간입니다: bought a book at the shop yesterday."),
 ],

 # ── Unit 107 · 어순 2 (동사와 부사) ─────────────────────────────────────
 107: [
  ("bunsho", "가장 자연스러운 어순은?",
   "g1", "다음 중 빈도부사의 위치가 바른 문장은?",
   ["She always walks to work.", "She walks always to work.", "Always she walks to work.", "She walks to work always."], 0,
   "빈도부사 always는 일반동사 앞에 둡니다: She always walks ..."),
 ],

 # ── Unit 108 · still, yet, already · no longer ──────────────────────────
 108: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "She doesn't live here ___ .",
   ["anymore", "still", "yet", "already"], 0,
   "부정문에서 '더 이상 ~하지 않는다'는 not ... anymore입니다. (= no longer)"),
 ],

 # ── Unit 109 · even ─────────────────────────────────────────────────────
 109: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "I'll go ___ if it rains.",
   ["even", "even though", "although", "despite"], 0,
   "if 절을 강조해 '비가 와도'라는 뜻을 만드는 것은 even입니다. even though·although 뒤에는 절이 바로 옵니다."),
 ],

 # ── Unit 110 · although / though / in spite of / despite ────────────────
 110: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ feeling ill, he came to work.",
   ["Despite", "Although", "Even though", "However"], 0,
   "뒤에 명사구(-ing)가 오므로 전치사 Despite를 씁니다. Although·Even though 뒤에는 절이 옵니다."),
 ],

 # ── Unit 111 · in case ──────────────────────────────────────────────────
 111: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "Let's buy some snacks ___ we get hungry.",
   ["in case", "if", "unless", "so"], 0,
   "혹시 모르니 대비하는 것은 in case입니다. if는 조건, in case는 대비입니다."),
 ],

 # ── Unit 112 · unless / as long as / provided ───────────────────────────
 112: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "___ you study hard, you won't pass the exam.",
   ["Unless", "If", "As long as", "Provided"], 0,
   "'열심히 공부하지 않으면'은 Unless you study hard입니다."),
 ],

 # ── Unit 113 · as (시간과 이유) ─────────────────────────────────────────
 113: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ it was raining, we stayed inside.",
   ["As", "Like", "Despite", "During"], 0,
   "이유를 나타내는 접속사 as(~이므로)입니다. Like·Despite·During 뒤에는 절을 쓸 수 없습니다."),
 ],

 # ── Unit 114 · like와 as ────────────────────────────────────────────────
 114: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "He used a box ___ a table.",
   ["as", "like", "such", "as if"], 0,
   "상자'로서' 탁자 역할을 했다는 뜻이라 as를 씁니다. like는 '~처럼' 비유입니다."),
 ],

 # ── Unit 115 · like / as if / as though ─────────────────────────────────
 115: [
  ("bunpo", "빈칸에 알맞은 형태를 고르세요",
   "g1", "She looked as if she ___ a ghost.",
   ["had seen", "saw", "sees", "has seen"], 0,
   "과거에 있었던 일을 사실이 아닌 것처럼 말할 때 as if + 과거완료를 씁니다."),
 ],

 # ── Unit 116 · for, during, while ───────────────────────────────────────
 116: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "We stayed inside ___ the storm.",
   ["during", "while", "for", "at"], 0,
   "the storm(명사) 앞에는 during을 씁니다. while 뒤에는 절이 옵니다."),
 ],

 # ── Unit 117 · by와 until · by the time ... ─────────────────────────────
 117: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ the time we got there, the shop had closed.",
   ["By", "Until", "At", "In"], 0,
   "by the time + 절은 '~할 때쯤이면'이라는 뜻입니다. Until은 계속되는 시점을 나타냅니다."),
 ],

 # ── Unit 118 · at / on / in (시간) ──────────────────────────────────────
 118: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "We're meeting ___ Friday morning.",
   ["on", "in", "at", "by"], 0,
   "특정한 날(Friday morning)에는 on을 씁니다."),
 ],

 # ── Unit 119 · on time과 in time · at the end와 in the end ──────────────
 119: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "___ the end of the film, everyone was crying.",
   ["At", "In", "On", "By"], 0,
   "영화의 끝부분이라는 지점은 at the end of입니다. '결국'이라는 뜻은 in the end입니다."),
 ],

 # ── Unit 120 · in / at / on (장소) 1 ────────────────────────────────────
 120: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "I put the milk ___ the fridge.",
   ["in", "on", "at", "to"], 0,
   "무언가 안에 넣을 때는 in을 씁니다."),
 ],

 # ── Unit 121 · in / at / on (장소) 2 ────────────────────────────────────
 121: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "We're going to stay ___ a hotel near the beach.",
   ["at", "on", "to", "by"], 0,
   "호텔이라는 한 지점에 머무는 것은 at a hotel입니다."),
 ],

 # ── Unit 122 · in / at / on (장소) 3 ────────────────────────────────────
 122: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "I usually go to work ___ foot.",
   ["on", "by", "in", "at"], 0,
   "걸어서 간다는 뜻은 on foot입니다. 차·버스는 by car, by bus입니다."),
 ],

 # ── Unit 123 · to / at / in / into ──────────────────────────────────────
 123: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "I'm going ___ home now.",
   ["(전치사 없음)", "to", "at", "in"], 0,
   "home 앞에는 전치사를 쓰지 않습니다: go home, be at home."),
 ],

 # ── Unit 124 · in / at / on (기타 용법) ─────────────────────────────────
 124: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "She's ___ a good mood today.",
   ["in", "on", "at", "with"], 0,
   "기분·상태를 나타내는 in a good mood입니다."),
 ],

 # ── Unit 125 · by ───────────────────────────────────────────────────────
 125: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "We travelled to Jeju ___ plane.",
   ["by", "in", "on", "at"], 0,
   "교통수단 앞에는 by를 씁니다: by plane, by train, by bus."),
 ],

 # ── Unit 126 · 명사 + 전치사 ────────────────────────────────────────────
 126: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "She has a very positive attitude ___ work.",
   ["to", "on", "for", "of"], 0,
   "attitude to/towards something으로 '~에 대한 태도'를 말합니다."),
 ],

 # ── Unit 127 · 형용사 + 전치사 1 ────────────────────────────────────────
 127: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "He's very proud ___ his son.",
   ["of", "about", "with", "to"], 0,
   "proud of로 '~을 자랑스러워하다'를 말합니다."),
 ],

 # ── Unit 128 · 형용사 + 전치사 2 ────────────────────────────────────────
 128: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "This is similar ___ that one.",
   ["to", "with", "from", "of"], 0,
   "similar to로 '~와 비슷하다'를 말합니다. different from과 짝을 이룹니다."),
 ],

 # ── Unit 129 · 동사 + 전치사 1 (to와 at) ───────────────────────────────
 129: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "She explained the rules ___ us.",
   ["to", "at", "for", "with"], 0,
   "explain something to somebody로 '~에게 설명하다'를 말합니다."),
 ],

 # ── Unit 130 · 동사 + 전치사 2 (about / for / of / after) ───────────────
 130: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "Who is going to pay ___ the meal?",
   ["for", "of", "about", "on"], 0,
   "pay for something으로 '~값을 지불하다'를 말합니다."),
 ],

 # ── Unit 131 · 동사 + 전치사 3 (about과 of) ────────────────────────────
 131: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "Can you think ___ a better idea?",
   ["of", "about", "for", "on"], 0,
   "think of는 '생각해 내다'입니다. think about은 '곰곰이 생각하다'입니다."),
 ],

 # ── Unit 132 · 동사 + 전치사 4 (of / for / from / on) ───────────────────
 132: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "Who paid ___ the tickets?",
   ["for", "of", "on", "with"], 0,
   "pay for something으로 '~값을 내다'를 말합니다."),
 ],

 # ── Unit 133 · 동사 + 전치사 5 (in / into / with / to / on) ─────────────
 133: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "We divided the money ___ three parts.",
   ["into", "in", "to", "with"], 0,
   "divide ... into ...로 '~을 ~로 나누다'를 말합니다."),
 ],

 # ── Unit 134 · 동사구 1 (소개) ─────────────────────────────────────────
 134: [
  ("bunsho", "대명사를 바르게 쓴 문장은?",
   "g2", "\"Turn off the TV.\" 를 it으로 받아 다시 쓰면?",
   ["Turn it off.", "Turn off it.", "Turn on it.", "It turn off."], 0,
   "동사구의 목적어가 대명사이면 동사와 부사 사이에 둡니다: turn it off."),
 ],

 # ── Unit 135 · 동사구 2 (in / out) ─────────────────────────────────────
 135: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g1", "She walked ___ and sat down.",
   ["in", "out", "on", "up"], 0,
   "안으로 들어와 앉았다는 뜻이라 in을 씁니다: walked in."),
 ],

 # ── Unit 136 · 동사구 3 (out) ──────────────────────────────────────────
 136: [
  ("bunpo", "빈칸에 알맞은 동사구를 고르세요",
   "g1", "The candle ___ in the wind.",
   ["blew out", "blew up", "blew off", "blew down"], 0,
   "촛불이 바람에 꺼졌다는 뜻은 blow out입니다."),
 ],

 # ── Unit 137 · 동사구 4 (on / off 1) ───────────────────────────────
 137: [
  ("bunpo", "빈칸에 알맞은 동사구를 고르세요",
   "g2", "Don't forget to ___ your shoes before you come in.",
   ["take off", "take on", "take up", "take over"], 0,
   "신발을 벗는다는 뜻은 take off입니다."),
 ],

 # ── Unit 138 · 동사구 5 (on / off 2) ───────────────────────────────
 138: [
  ("bunpo", "빈칸에 알맞은 동사구를 고르세요",
   "g2", "We should ___ the meeting until everyone is back.",
   ["put off", "put on", "put up", "put out"], 0,
   "회의를 미룬다는 뜻은 put off입니다."),
 ],

 # ── Unit 139 · 동사구 6 (up / down) ────────────────────────────────
 139: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "Please ___ down and relax.",
   ["sit", "set", "seat", "sat"], 0,
   "sit down은 '앉다'입니다. set은 '높다', seat는 '자리에 앉히다'라는 다른 동사입니다."),
 ],

 # ── Unit 140 · 동사구 7 (up 1) ─────────────────────────────────────
 140: [
  ("bunpo", "빈칸에 알맞은 동사구를 고르세요",
   "g1", "Let's ___ the kitchen before the guests arrive.",
   ["clean up", "clean out", "clean off", "clean down"], 0,
   "부엌을 깨끗이 정리한다는 뜻은 clean up입니다."),
 ],

 # ── Unit 141 · 동사구 8 (up 2) ─────────────────────────────────────
 141: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "Can you ___ up the main points of the meeting?",
   ["sum", "add", "make", "take"], 0,
   "핵심을 요약한다는 뜻은 sum up입니다."),
 ],

 # ── Unit 142 · 동사구 9 (away / back) ──────────────────────────────
 142: [
  ("bunpo", "빈칸에 알맞은 말을 고르세요",
   "g2", "She promised to be ___ by six.",
   ["back", "away", "out", "off"], 0,
   "돌아온다는 뜻은 be back입니다."),
 ],
}
