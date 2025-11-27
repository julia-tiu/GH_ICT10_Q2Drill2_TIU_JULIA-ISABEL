from pyscript import display 

weather_today = {
    "location": "Manila",
    "temperature_c": 32,
    "humidity": 78,
    "condition": "Sunny"
} #  dictionary creation

display((weather_today), target='output') # full dictionary

display(weather_today['temperature_c'], target='output') # accessing value using key

weather_today['condition']='Cloudy' # modifying value using key

weather_today['heat_index']=38 # adding new key-value pair

display(weather_today, target='output') # displaying updated dictionary