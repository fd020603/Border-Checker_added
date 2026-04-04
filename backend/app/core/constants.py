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

EU_EEA_COUNTRIES = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE",
    "GR", "HU", "IS", "IE", "IT", "LV", "LI", "LT", "LU", "MT", "NL",
    "NO", "PL", "PT", "RO", "SK", "SI", "ES", "SE"
}

AWS_REGION_TO_COUNTRY = {
    "eu-central-1": "DE",
    "eu-west-1": "IE",
    "eu-west-2": "UK",
    "eu-west-3": "FR",
    "eu-north-1": "SE",
    "us-east-1": "US",
    "us-east-2": "US",
    "us-west-1": "US",
    "us-west-2": "US",
    "ap-northeast-1": "JP",
    "ap-northeast-2": "KR",
    "ap-southeast-1": "SG",
    "ap-southeast-2": "AU",
    "ca-central-1": "CA",
    "sa-east-1": "BR"
}

EU_ADEQUACY_COUNTRIES = {
    "AD", "AR", "CA", "FO", "GG", "IL", "IM", "JP", "JE", "NZ",
    "KR", "CH", "UY", "UK"
}