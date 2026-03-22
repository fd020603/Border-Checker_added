import json
import os

def load_json(file_path):
    if not os.path.exists(file_path):
        return None
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def evaluate(event, policy_pack):
    """
    입력된 event와 정책 팩의 규칙들을 비교하여 최종 판정을 내립니다. 
    """
    print(f"\n--- [{policy_pack['pack_id']}] 정책 평가 시작 ---")
    
    final_decision = "allow" # 기본값은 허용 [cite: 102]
    triggered_rules = []

    for rule in policy_pack['rules']:
        # 규칙의 condition과 입력값이 일치하는지 확인 (Matcher) [cite: 161]
        condition = rule['condition']
        match = all(event.get(k) == v for k, v in condition.items())

        if match:
            # 규칙이 발동됨 (Triggered) [cite: 130]
            triggered_rules.append(rule)
            
            # 우선순위에 따른 결정 처리 (Resolver) [cite: 103, 162]
            # 여기서는 단순하게 'deny'가 발견되면 즉시 최종 결정으로 확정하는 로직
            if rule['decision'] == "DENY":
                final_decision = "deny"
            elif rule['decision'] == "ALLOW_WITH_CONDITIONS" and final_decision != "deny":
                final_decision = "allow_with_conditions"
            
            print(f"🚩 규칙 발동: {rule['rule_id']} ({rule['title']}) -> {rule['decision']}")

    return {
        "final_decision": final_decision,
        "triggered_rules": [r['rule_id'] for r in triggered_rules],
        "message": triggered_rules[-1]['message'] if triggered_rules else "모든 정책을 통과했습니다."
    }

if __name__ == "__main__":
    # 테스트를 위한 파일 경로 설정
    p_path = "backend/app/policy_packs/gdpr_pack.json"
    e_path = "backend/app/sample_inputs/test_case.json"
    
    policy = load_json(p_path)
    event = load_json(e_path)
    
    if policy and event:
        result = evaluate(event, policy)
        print(f"\n[최종 판정 결과]: {result['final_decision'].upper()}")
        print(f"근거 메시지: {result['message']}")
