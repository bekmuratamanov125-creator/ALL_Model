from rest_framework import serializers
from .models import (
    StudentPerformance,
    House,
    Titanic,
    Bank,
    Diabetes,
    Avocado,
    Mushrooms,
    Telecom
)

class StudentPerformanceSerializer(serializers.Serializer):
    gender = serializers.CharField()
    race_ethnicity = serializers.CharField()
    parent_education = serializers.CharField()
    lunch = serializers.CharField()
    test_preparation = serializers.CharField()
    math_score = serializers.IntegerField()
    reading_score = serializers.IntegerField()

class HouseSerializer(serializers.Serializer):
    GrLivArea = serializers.IntegerField()
    YearBuilt = serializers.IntegerField()
    GarageCars = serializers.IntegerField()
    TotalBsmtSF = serializers.IntegerField()
    FullBath = serializers.IntegerField()
    OverallQual = serializers.IntegerField()
    Neighborhood = serializers.CharField()


class TitanicSerializer(serializers.Serializer):
    pclass = serializers.IntegerField()
    sex = serializers.CharField()
    age = serializers.FloatField()
    fare =  serializers.FloatField()
    familySize = serializers.IntegerField()
    embarked = serializers.CharField()
    sibSp = serializers.IntegerField()


class BankSerializer(serializers.Serializer):
    person_age = serializers.IntegerField()
    person_gender = serializers.CharField()
    person_education = serializers.CharField()
    person_income = serializers.FloatField()
    person_emp_exp = serializers.IntegerField()
    person_home_ownership = serializers.CharField()
    loan_amnt = serializers.FloatField()
    loan_intent = serializers.CharField()
    loan_int_rate = serializers.FloatField()
    loan_percent_income = serializers.FloatField()
    cb_person_cred_hist_length = serializers.FloatField()
    credit_score = serializers.IntegerField()
    previous_loan_defaults_on_file = serializers.CharField()


class DiabetesSerializer(serializers.Serializer):
    pregnancies = serializers.IntegerField()
    glucose = serializers.IntegerField()
    bloodPressure = serializers.IntegerField()
    skinThickness = serializers.IntegerField()
    insulin = serializers.IntegerField()
    BMI = serializers.FloatField()
    diabetesPedigreeFunction = serializers.FloatField()
    Age = serializers.IntegerField()


class AvocadoSerializer(serializers.Serializer):
    firmness = serializers.FloatField()
    hue = serializers.IntegerField()
    saturation =serializers.IntegerField()
    brightness = serializers.IntegerField()
    color_category = serializers.CharField()
    sound_db = serializers.IntegerField()
    weight_g = serializers.IntegerField()
    size_cm3 = serializers.IntegerField()


class MushroomSerializer(serializers.Serializer):
    cap_shape = serializers.CharField()
    cap_surface = serializers.CharField()
    cap_color = serializers.CharField()
    bruises = serializers.CharField()
    odor = serializers.CharField()
    gill_attachment = serializers.CharField()
    gill_spacing = serializers.CharField()
    gill_size = serializers.CharField()
    gill_color = serializers.CharField()
    stalk_shape = serializers.CharField()
    stalk_root = serializers.CharField()
    stalk_surface_above_ring = serializers.CharField()
    stalk_surface_below_ring = serializers.CharField()
    stalk_color_above_ring = serializers.CharField()
    stalk_color_below_ring = serializers.CharField()
    veil_type = serializers.CharField()
    veil_color = serializers.CharField()
    ring_number = serializers.CharField()
    ring_type = serializers.CharField()
    spore_print_color = serializers.CharField()
    population = serializers.CharField()
    habitat = serializers.CharField()


class TelecomSerializer(serializers.Serializer):
    tenure = serializers.IntegerField()
    monthlyCharges = serializers.FloatField()
    totalCharges = serializers.FloatField()
    contract = serializers.CharField()
    internetService = serializers.CharField()
    onlineSecurity = serializers.CharField()
    techSupport = serializers.CharField()
    churn = serializers.IntegerField()