import  joblib
import os
from rest_framework import views, status
from rest_framework.response import Response
from .serializers import (StudentPerformanceSerializer, HouseSerializer,
                          TitanicSerializer, BankSerializer, DiabetesSerializer,
                          AvocadoSerializer, MushroomSerializer, TelecomSerializer)
from django.conf import settings

#StudentPerformance
new_gender_list = ['male']
new_race_list = ['group B', 'group E', 'group C', 'group D']
new_parent_list = ["bachelor' s degree", 'high school', "master's degree", 'come college', 'come high school']
new_lunch_list = ['standard']
new_test_list = ['none']



#House
neighborhoods = ['BrDale', 'BrkSide', 'ClearCr', 'CollgCr', 'Crawfor', 'Edwards',
                'Gilbert', 'IDOTRR', 'MeadowV','Mitchel', 'NAmes', 'NPkVill',
                'NWAmes', 'NoRidge', 'NridgHt', 'OldTown', 'SWISU', 'Sawyer',
                'SawyerW', 'Somerst', 'StoneBr', 'Timber', '_Veenker', 'Blueste_1']


#Titanic


#Bank
person_genders = ['male', 'female']
person_educations = ['Bachelor', 'Doctorate', 'High School', 'Master']
person_home_ownerships = ['OTHER', 'OWN', 'RENT']
loan_intents = ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE']
previous_loan_defaults_on_files =  ['Yes', 'No']


#Dibetes
color_category_list = ['dark', 'green', 'purple', 'black']


#Mushroom
cap_shape_list = ['b', 'c', 'f', 'k', 's', 'x']
cap_surface_list = ['f', 'g', 's', 'y']
cap_color_list = ['b', 'c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']
bruises_list = ['f', 't']
odor_list = ['a', 'c', 'f', 'l', 'm', 'n', 'p', 's', 'y']
gill_attachment_list = ['a', 'f']
gill_spacing_list = ['c', 'w']
gill_size_list = ['b', 'n']
gill_color_list = ['b', 'e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y']
stalk_shape_list = ['e', 't']
stalk_root_list = ['?', 'b', 'c', 'e', 'r']
stalk_surface_above_ring_list = ['f', 'k', 's', 'y']
stalk_surface_below_ring_list = ['f', 'k', 's', 'y']
stalk_color_above_ring_list = ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
stalk_color_below_ring_list = ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
veil_type_list = ['p']
veil_color_list = ['n', 'o', 'w', 'y']
ring_number_list = ['n', 'o', 't']
ring_type_list = ['e', 'f', 'l', 'n', 'p']
spore_print_color_list = ['b', 'h', 'k', 'n', 'o', 'r', 'u', 'w', 'y']
population_list = ['a', 'c', 'n', 's', 'v', 'y']
habitat_list = ['d', 'g', 'l', 'm', 'p', 'u', 'w']




def safe_load(path):
    try:
        return joblib.load(path)
    except Exception as e:
        print(f"[LOAD ERROR] {path} -> {e}")
        return None

model_student = None

def get_student_model():
    global model_student
    if model_student is None:
        model_student = joblib.load(os.path)
    return model_student





#model
model_student_path = os.path.join(settings.BASE_DIR, 'joblib_model','student_model.pkl')
model_house_path = os.path.join(settings.BASE_DIR, 'joblib_model','house_model (1).pkl')
model_house = joblib.load(model_house_path)
model_titanic_path = os.path.join(settings.BASE_DIR, 'joblib_model','titanic_model.pkl')
model_titanic = joblib.load(model_titanic_path)
model_bank_path = os.path.join(settings.BASE_DIR, 'joblib_model','model_bank (1).pkl')
model_bank = joblib.load(model_bank_path)
model_diabetes_path = os.path.join(settings.BASE_DIR, 'joblib_model','diabetes_model.pkl')
model_diabetes = joblib.load(model_diabetes_path)
model_avocado_path = os.path.join(settings.BASE_DIR, 'joblib_model','avocado_model (1).pki')
model_avocado = joblib.load(model_avocado_path)
model_mushroom_path = os.path.join(settings.BASE_DIR, 'joblib_model','Mushroom_model.pkl')
model_mushroom = joblib.load(model_mushroom_path)
model_telecom_path = os.path.join(settings.BASE_DIR, 'joblib_model','telecom_model.pkl')
model_telecom = joblib.load(model_telecom_path)


#scaler
scaler_student_path = os.path.join(settings.BASE_DIR, 'joblib_model','student_scaler.pkl')
scaler_student = joblib.load(scaler_student_path)
scaler_house_path = os.path.join(settings.BASE_DIR, 'joblib_model','house_scaler (1).pkl')
scaler_house = joblib.load(scaler_house_path)
scaler_titanic_path = os.path.join(settings.BASE_DIR, 'joblib_model','titanic_scaler.pkl')
scaler_titanic = joblib.load(scaler_titanic_path)
scaler_bank_path = os.path.join(settings.BASE_DIR, 'joblib_model','scaler_bank (1).pkl')
scaler_bank = joblib.load(scaler_bank_path)
scaler_diabetes_path = os.path.join(settings.BASE_DIR, 'joblib_model','diabetes_scaler.pkl')
scaler_diabetes = joblib.load(scaler_diabetes_path)
scaler_avocado_path = os.path.join(settings.BASE_DIR, 'joblib_model','avocado_scaler (1).pki')
scaler_avocado = joblib.load(scaler_avocado_path)
scaler_mushroom_path = os.path.join(settings.BASE_DIR, 'joblib_model','scaler_model.pkl')
scaler_mushroom = joblib.load(scaler_mushroom_path)
scaler_telecom_path = os.path.join(settings.BASE_DIR, 'joblib_model','telecom_scaler.pkl')
scaler_telecom = joblib.load(scaler_telecom_path)

_models = {}

def get_model(name):
    if name not in _models:
        path = os.path.join(settings.BASE_DIR,  'joblib_model', name)
        _models[name] = joblib.load(path)
    return _models[name]

class StudentPerformanceViews(views.APIView):
    def post(self, request):
        serializers = StudentPerformanceSerializer(data=request.data)
        if serializers.is_valid():
            student_data = serializers.validated_data
            new_gender = student_data.pop('gender')
            gender1or_0 = [1 if new_gender == i else 0 for i in new_gender_list]
            new_race = student_data.pop('race_ethnicity')
            race1or_0 = [1 if new_race == i else 0 for i in new_race_list]
            new_parent = student_data.pop('parent_education')
            parent1_0 = [1 if new_parent == i else 0 for i in new_parent_list]
            new_lunch = student_data.pop('lunch')
            lunch1_0 = [1 if new_lunch == i else 0 for i in new_lunch_list]
            new_test = student_data.pop('test_preparation')
            test1_0 = [1 if new_test == i else 0 for i in new_test_list]

            features = (list(student_data.values())
                        + gender1or_0
                        + race1or_0
                        + parent1_0
                        + lunch1_0
                        + test1_0)
            scaled_data = scaler_student.transform([features])
            pred = model_student.predict(scaled_data)[0]
            return Response({'predict': round(pred), 'data': student_data}, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)



class HouseViews(views.APIView):
    def post(self, request):
        serializers = HouseSerializer(data=request.data)
        if serializers.is_valid():
            house_data = serializers.validated_data
            neighborhood = house_data.pop('Neighborhood')
            neighborhood_1_0 = [1 if neighborhood == i else 0 for i in neighborhoods]

            features = list(house_data.values()) + neighborhood_1_0
            scaler_data = scaler_house.transform([features])
            pred = model_house.predict(scaler_data)[0]
            return Response({'house predict price': round(pred), 'data': house_data}, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)


class TitanicViews(views.APIView):
    def post(self, request):
        serializer = TitanicSerializer(data=request.data)
        if serializer.is_valid():
            titanic_data = serializer.validated_data
            sex = 1 if titanic_data['Sex'] == "male" else 0
            embarked_map = {"S": 0, "C": 1, "Q": 2}
            embarked = embarked_map[titanic_data['Embarked']]
            data = [
                titanic_data['Pclass'],
                sex,
                titanic_data['Age'],
                titanic_data['Fare'],
                titanic_data['FamilySize'],
                embarked,
                titanic_data['SibSp']
            ]
            print("FEATURE COUNT:", len(data))
            scaled_data = scaler_titanic.transform([data])
            pred = model_titanic.predict(scaled_data)[0]
            return Response({"Person": "Alive" if pred == 1 else "Not Alive"},status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BankViews(views.APIView):
    def post(self, request):
        serializer = BankSerializer(data=request.data)
        if serializer.is_valid():
            bank_data = serializer.validated_data
            person_gender = bank_data.pop('person_gender')
            person_gender_1_0 = [1 if person_gender == i else 0 for i in person_genders]
            person_education = bank_data.pop('person_education')
            person_education_1_0 = [1 if person_education == i else 0 for i in person_educations]
            person_home_ownership = bank_data.pop('person_home_ownership')
            person_home_ownership_1_0 = [1 if person_home_ownership == i else 0 for i in person_home_ownerships]
            loan_intent = bank_data.pop('loan_intent')
            loan_intent_1_0 = [1 if loan_intent == i else 0 for i in loan_intents]
            previous_loan_defaults_on_file = bank_data.pop('previous_loan_defaults_on_file')
            previous_loan_defaults_on_file_1_0 = [
                1 if previous_loan_defaults_on_file == i else 0
                for i in previous_loan_defaults_on_files
            ]
            data = (
                list(bank_data.values())
                + person_gender_1_0
                + person_education_1_0
                + person_home_ownership_1_0
                + loan_intent_1_0
                + previous_loan_defaults_on_file_1_0
            )
            scaled_data = scaler_bank.transform([data])
            pred = model_bank.predict(scaled_data)[0]
            new_data = 'Approved' if pred == 1 else 'Rejected'
            return Response({'Predict': new_data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DiabetesViews(views.APIView):
    def post(self, request):
        serializer = DiabetesSerializer(data=request.data)
        if serializer.is_valid():
            diabetes_data = serializer.validated_data
            data = list(diabetes_data.values())
            scaled_data = scaler_diabetes.transform([data])
            pred = model_diabetes.predict(scaled_data)[0]
            new_data = 'diabetes' if pred == 1 else 'no'
            return Response({'Predict': new_data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AvocadoViews(views.APIView):
    def post(self, request):
        serializer = AvocadoSerializer(data=request.data)
        if serializer.is_valid():
            avocado_data = serializer.validated_data
            color = avocado_data['color_category']
            color_features = [1 if color == i else 0 for i in color_category_list]
            final_features = [
                avocado_data['firmness'],
                avocado_data['hue'],
                avocado_data['saturation'],
                avocado_data['brightness'],
                avocado_data['sound_db'],
                avocado_data['weight_g'],
                avocado_data['size_cm3'],
            ] + color_features
            scaled_data = scaler_avocado.transform([final_features])
            pred = model_avocado.predict(scaled_data)[0]
            pred_labels = {
                1: 'hard',
                2: 'pre-condition',
                3: 'breaking',
                4: 'firm-ripe',
                5: 'ripe',
            }
            label = pred_labels.get(int(pred), 'unknown')
            return Response({'Answer': label}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MushroomViews(views.APIView):
    def post(self, request):
        serializer = MushroomSerializer(data=request.data)
        if serializer.is_valid():
            mushroom_data = serializer.validated_data
            cap_shape = mushroom_data.pop('cap_shape')
            cap_shape_1_0 = [1 if cap_shape == i else 0 for i in cap_shape_list]
            cap_surface = mushroom_data.pop('cap_surface')
            cap_surface_1_0 = [1 if cap_surface == i else 0 for i in cap_surface_list]
            cap_color = mushroom_data.pop('cap_color')
            cap_color_1_0 = [1 if cap_color == i else 0 for i in cap_color_list]
            bruises = mushroom_data.pop('bruises')
            bruises_1_0 = [1 if bruises == i else 0 for i in bruises_list]
            odor = mushroom_data.pop('odor')
            odor_1_0 = [1 if odor == i else 0 for i in odor_list]
            gill_attachment = mushroom_data.pop('gill_attachment')
            gill_attachment_1_0 = [1 if gill_attachment == i else 0 for i in gill_attachment_list]
            gill_spacing = mushroom_data.pop('gill_spacing')
            gill_spacing_1_0 = [1 if gill_spacing == i else 0 for i in gill_spacing_list]
            gill_size = mushroom_data.pop('gill_size')
            gill_size_1_0 = [1 if gill_size == i else 0 for i in gill_size_list]
            gill_color = mushroom_data.pop('gill_color')
            gill_color_1_0 = [1 if gill_color == i else 0 for i in gill_color_list]
            stalk_shape = mushroom_data.pop('stalk_shape')
            stalk_shape_1_0 = [1 if stalk_shape == i else 0 for i in stalk_shape_list]
            stalk_root = mushroom_data.pop('stalk_root')
            stalk_root_1_0 = [1 if stalk_root == i else 0 for i in stalk_root_list]
            stalk_surface_above_ring = mushroom_data.pop('stalk_surface_above_ring')
            stalk_surface_above_ring_1_0 = [1 if stalk_surface_above_ring == i else 0 for i in stalk_surface_above_ring_list]
            stalk_surface_below_ring = mushroom_data.pop('stalk_surface_below_ring')
            stalk_surface_below_ring_1_0 = [1 if stalk_surface_below_ring == i else 0 for i in stalk_surface_below_ring_list]
            stalk_color_above_ring = mushroom_data.pop('stalk_color_above_ring')
            stalk_color_above_ring_1_0 = [1 if stalk_color_above_ring == i else 0 for i in stalk_color_above_ring_list]
            stalk_color_below_ring = mushroom_data.pop('stalk_color_below_ring')
            stalk_color_below_ring_1_0 = [1 if stalk_color_below_ring == i else 0 for i in stalk_color_below_ring_list]
            veil_type = mushroom_data.pop('veil_type')
            veil_type_1_0 = [1 if veil_type == i else 0 for i in veil_type_list]
            veil_color = mushroom_data.pop('veil_color')
            veil_color_1_0 = [1 if veil_color == i else 0 for i in veil_color_list]
            ring_number = mushroom_data.pop('ring_number')
            ring_number_1_0 = [1 if ring_number == i else 0 for i in ring_number_list]
            ring_type = mushroom_data.pop('ring_type')
            ring_type_1_0 = [1 if ring_type == i else 0 for i in ring_type_list]
            spore_print_color = mushroom_data.pop('spore_print_color')
            spore_print_color_1_0 = [1 if spore_print_color == i else 0 for i in spore_print_color_list]
            population = mushroom_data.pop('population')
            population_1_0 = [1 if population == i else 0 for i in population_list]
            habitat = mushroom_data.pop('habitat')
            habitat_1_0 = [1 if habitat == i else 0 for i in habitat_list]
            data = (
                list(mushroom_data.values())
                + cap_shape_1_0
                + cap_surface_1_0
                + cap_color_1_0
                + bruises_1_0
                + odor_1_0
                + gill_attachment_1_0
                + gill_spacing_1_0
                + gill_size_1_0
                + gill_color_1_0
                + stalk_shape_1_0
                + stalk_root_1_0
                + stalk_surface_above_ring_1_0
                + stalk_surface_below_ring_1_0
                + stalk_color_above_ring_1_0
                + stalk_color_below_ring_1_0
                + veil_type_1_0
                + veil_color_1_0
                + ring_number_1_0
                + ring_type_1_0
                + spore_print_color_1_0
                + population_1_0
                + habitat_1_0
            )
            scaled_data = scaler_mushroom.transform([data])
            pred = model_mushroom.predict(scaled_data)[0]
            new_data = {1: 'poisonous', 0: 'edible'}
            return Response({'Mushroom': new_data[pred], 'data': mushroom_data},status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TelecomViews(views.APIView):
    def post(self, request):
        serializer = TelecomSerializer(data=request.data)
        if serializer.is_valid():
            telecom_data = serializer.validated_data
            contract = telecom_data.pop('Contract')
            contract_1_0 = [
                1 if contract == 'One year' else 0,
                1 if contract == 'Two year' else 0
            ]

            internet_service = telecom_data.pop('InternetService')
            internet_service_1_0 = [
                1 if internet_service == 'Fiber optic' else 0,
                1 if internet_service == 'No' else 0
            ]

            online_security = telecom_data.pop('OnlineSecurity')
            online_security_1_0 = [
                1 if online_security == 'Yes' else 0,
                1 if online_security == 'No internet service' else 0
            ]
            tech_support = telecom_data.pop('TechSupport')
            tech_support_1_0 = [
                1 if tech_support == 'Yes' else 0,
                1 if tech_support == 'No internet service' else 0
            ]
            data = (
                list(telecom_data.values())
                + contract_1_0
                + internet_service_1_0
                + online_security_1_0
                + tech_support_1_0
            )
            scaled_data = scaler_telecom.transform([data])
            pred = model_telecom.predict(scaled_data)[0]
            new_data = {1: 'Yes', 0: 'No'}
            return Response({'Telecom': new_data[pred],'data': telecom_data},status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


