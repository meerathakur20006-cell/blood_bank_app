from geopy.distance import geodesic
from database import get_connection

def search_hospitals(user_lat,user_lon,blood_group):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT h.*, b.blood_group, b.units_available,
           d.doctor_name, d.specialization, d.available
    FROM hospitals h
    JOIN blood_inventory b ON h.id=b.hospital_id
    LEFT JOIN doctors d ON h.id=d.hospital_id
    WHERE b.blood_group=%s
    """

    cursor.execute(query,(blood_group,))

    results = cursor.fetchall()

    nearby=[]

    for r in results:

        hospital_location=(r['latitude'],r['longitude'])
        user_location=(user_lat,user_lon)

        distance=geodesic(user_location,hospital_location).km

        if distance<=10:

            r['distance']=round(distance,2)
            nearby.append(r)

    nearby.sort(key=lambda x:x['distance'])

    return nearby