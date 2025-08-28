import random

# 가능한 타격 결과
batting_results = ['아웃', '안타', '2루타', '3루타', '홈런']

# 결과 확률 조정 (가중치)
weights = [0.4, 0.3, 0.15, 0.1, 0.05]

def at_bat():
    return random.choices(batting_results, weights)[0]

def play_half_inning(team_name):
    outs = 0
    bases = [False, False, False]  # 1루, 2루, 3루
    score = 0

    print(f"\n{team_name} 공격 시작!")

    while outs < 3:
        result = at_bat()
        print(f"타석 결과: {result}")

        if result == '아웃':
            outs += 1
            print(f"아웃! 현재 아웃: {outs}")
        elif result == '안타':
            if bases[2]:  # 3루 주자 홈인
                score += 1
            bases = [True] + bases[:2]  # 주자 이동
        elif result == '2루타':
            if bases[2]:
                score += 1
            if bases[1]:
                score += 1
            bases = [False, True, bases[0]]  # 주자 이동
        elif result == '3루타':
            score += sum(bases)  # 모든 주자 홈인
            bases = [False, False, True]
        elif result == '홈런':
            score += 1 + sum(bases)
            bases = [False, False, False]
            print("홈런!")

        print(f"현재 점수: {score}, 루상: {bases}")

    print(f"이닝 종료! {team_name} 이닝 점수: {score}")
    return score

def play_game():
    innings = 9
    user_total = 0
    com_total = 0

    for inning in range(1, innings + 1):
        print(f"\n====================\n{inning}회")
        user_total += play_half_inning("사용자")
        com_total += play_half_inning("컴퓨터")
        print(f"\n>> {inning}회 종료: 사용자 {user_total} - 컴퓨터 {com_total}")

    print("\n🏁 경기 종료!")
    if user_total > com_total:
        print(f"🎉 사용자 승리! {user_total} : {com_total}")
    elif user_total < com_total:
        print(f"💻 컴퓨터 승리! {com_total} : {user_total}")
    else:
        print(f"🤝 무승부! {user_total} : {com_total}")

# 게임 실행
play_game()
