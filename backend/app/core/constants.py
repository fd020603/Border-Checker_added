# backend/app/core/constants.py

# AWS 리전명을 국가 코드로 변환하는 매핑 
AWS_REGION_TO_COUNTRY = {
    "eu-central-1": "DE",  # 독일
    "eu-west-1": "IE",     # 아일랜드
    "us-east-1": "US",     # 미국
    "ap-northeast-2": "KR" # 한국
}

# GDPR 적정성 결정(Adequacy)을 받은 국가 목록 [cite: 4, 5, 11]
EU_ADEQUACY_COUNTRIES = {"KR", "JP", "UK", "CA", "CH", "IL"}