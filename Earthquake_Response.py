import os
import json
import time 
import requests

# Class structure for storing earthquake data
class EQ_Info:
    def __init__(self , my_loc,time, place, mag, ty):
        self.my_loc = my_loc
        self.time=time
        self.place=place
        self.mag=mag
        self.typeh=ty

# Getting the daily earthquake information from the USGS website in json format    
data = requests.get("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson")
data = json.loads(data.text)

# extracting the most useful information such as coordinates, magnitude and location
for i in (data["features"]):
    obj = EQ_Info( i["geometry"]["coordinates"],i["properties"]["time"],i["properties"]["place"],i["properties"]["mag"],i["properties"]["type"])
    if obj.mag > 5: # if magnitude is> 5 then display the earthquakes. 
        print(obj.my_loc , obj.time , obj.place ,obj.mag,obj.typeh)
        


    


        
    



    

