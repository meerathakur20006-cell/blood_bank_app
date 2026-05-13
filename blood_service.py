# Simulated hospital blood bank database

blood_data = {
    
    "Yogi Hospital": {
        "A+": {"units_available": 4, "doctor_on_duty": "Dr. Shah"},
        "B+": {"units_available": 2, "doctor_on_duty": "Dr. Mehta"},
        "O+": {"units_available": 5, "doctor_on_duty": "Dr. Patel"}
    },

    "Chaitanya Multispeciality Hospital": {
        "A+": {"units_available": 1, "doctor_on_duty": "Dr. Desai"},
        "O+": {"units_available": 3, "doctor_on_duty": "Dr. Kulkarni"}
    },

    "Chaitanya Hospital": {
        "B+": {"units_available": 4, "doctor_on_duty": "Dr. Shah"},
        "AB+": {"units_available": 2, "doctor_on_duty": "Dr. Singh"}
    },

    "Marigold Child Care Hospital and Nicu": {
        "O+": {"units_available": 2, "doctor_on_duty": "Dr. Verma"},
        "A+": {"units_available": 3, "doctor_on_duty": "Dr. Shah"}
    },

    "Mukta General Hospital and Maternity Home": {
        "A+": {"units_available": 2, "doctor_on_duty": "Dr. Patel"},
        "B+": {"units_available": 1, "doctor_on_duty": "Dr. Mehta"}
    }

}


def get_blood_info(hospital_name, blood_group):

    if hospital_name in blood_data:
        hospital = blood_data[hospital_name]

        if blood_group in hospital:
            return hospital[blood_group]

    return None