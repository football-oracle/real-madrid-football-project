"Medical Records": {
        "table": "MEDICAL_RECORD", "pk": "RECORD_ID",
        "fields": [("PLAYER_ID", "Player ID", "int"), ("INJURY_TYPE", "Injury", "text"), ("INJURY_DATE", "Date (YYYY-MM-DD)", "date"), ("RETURN_DATE", "Return", "date")],
        "cols": ["RECORD_ID", "PLAYER_ID", "INJURY_TYPE", "INJURY_DATE", "RETURN_DATE"]
    },



    "Achievements": {
        "table": "ACHIEVEMENT", "pk": "ACHIEVEMENT_ID",
        "fields": [("ACHIEVEMENT_NAME", "Name", "text"), ("ACHIEVEMENT_YEAR", "Year", "int")],
        "cols": ["ACHIEVEMENT_ID", "ACHIEVEMENT_NAME", "ACHIEVEMENT_YEAR"]
    },


    "Stadium": {
        "table": "STADIUM", "pk": "STADIUM_ID",
        "fields": [("STADIUM_NAME", "Name", "text"), ("LOCATION", "Location", "text"), ("CAPACITY", "Capacity", "int"), ("OPENED_YEAR", "Year", "int")],
        "cols": ["STADIUM_ID", "STADIUM_NAME", "LOCATION", "CAPACITY", "OPENED_YEAR"]
    }

}

"Stadium": {
        "table": "STADIUM",
        "pk": "STADIUM_ID",
        "icon": "🏟",
        "fields": [
            ("STADIUM_NAME", "Stadium name", "text"),
            ("LOCATION", "Location", "text"),
            ("CAPACITY", "Capacity", "integer"),
            ("OPENED_YEAR", "Opened year", "integer"),
        ],
        "columns": [
            "STADIUM_ID", "STADIUM_NAME", "LOCATION",
            "CAPACITY", "OPENED_YEAR"
        ],
    },
};


