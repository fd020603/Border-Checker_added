# backend/app/services/merge_service.py
from app.core.constants import AWS_REGION_TO_COUNTRY, EU_ADEQUACY_COUNTRIES

def merge_and_derive(aws_data: dict, manual_data: dict):
    # 1. 두 소스 데이터를 하나로 병합 (수동 입력 우선) 
    merged = {**aws_data, **manual_data}
    
    # 2. 파생 필드: 리전 정보를 기반으로 국가 코드 도출 
    target_region = merged.get("target_region")
    merged["target_country"] = AWS_REGION_TO_COUNTRY.get(target_region, "UNKNOWN")
    
    # 3. 파생 필드: 해당 국가의 적정성 결정 여부 확인 [cite: 4, 5, 11]
    merged["adequacy_decision_exists"] = merged["target_country"] in EU_ADEQUACY_COUNTRIES
    
    # 4. 파생 필드: 제3국 이전 여부 판정 [cite: 4, 5, 11]
    # 데이터 주체가 EU인데 타겟이 EU/EEA가 아니면 제3국 이전으로 간주 [cite: 4, 11]
    merged["is_third_country_transfer"] = (
        merged.get("data_subject_region") == "EU" and 
        merged["target_country"] not in {"DE", "IE", "FR"} # 예시용 EU 국가셋
    )
    
    return merged