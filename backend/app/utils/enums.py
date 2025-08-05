from enum import Enum


class CompanyTypeEnum(str, Enum):
    CUSTOMER = "CUSTOMER"
    SIMPLI = "SIMPLI"
    PARTNER = "PARTNER"
    CUSTOMERS_CLIENT = "CUSTOMERS_CLIENT"


class UserTypeEnum(str, Enum):
    EMPLOYEE = "EMPLOYEE"
    CUSTOMER = "CUSTOMER"

