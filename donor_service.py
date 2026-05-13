from geopy.distance import geodesic
from database import get_connection

def find_donors(user_lat,user_lon,blood_group):

    conn=get_connection()
    cursor=conn.cursor(dictionary=True)

    cursor.execute(
    "SELECT * FROM donors WHERE blood_group=%s",
    (blood_group,)
    )

    donors=cursor.fetchall()

    nearby=[]

    for d in donors:

        dist=geodesic(
        (user_lat,user_lon),
        (d['latitude'],d['longitude'])
        ).km

        if dist<=10:

            d['distance']=round(dist,2)
            nearby.append(d)

    nearby.sort(key=lambda x:x['distance'])

    return nearby