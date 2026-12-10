tables = {



    "Players": {
        "table": "PLAYER", "pk": "PLAYER_ID",
        "fields": [("FIRST_NAME", "First Name", "text"), ("LAST_NAME", "Last Name", "text"), ("AGE", "Age", "int"), ("NATIONALITY", "Nationality", "text"), ("POSITION", "Position", "text"), ("PREFERRED_FOOT", "Foot", "choice"), ("HEIGHT_CM", "Height", "num"), ("WEIGHT_KG", "Weight", "num"), ("JERSEY_NUMBER", "Jersey #", "int"), ("SALARY", "Salary", "money"), ("JOINED_DATE", "Joined (YYYY-MM-DD)", "date"), ("CONTRACT_END_DATE", "Contract End", "date")],
        "cols": ["PLAYER_ID", "FIRST_NAME", "LAST_NAME", "AGE", "NATIONALITY", "POSITION", "PREFERRED_FOOT", "HEIGHT_CM", "WEIGHT_KG", "JERSEY_NUMBER", "SALARY", "JOINED_DATE", "CONTRACT_END_DATE"]
    },



    "Coaches": {
        "table": "COACH", "pk": "COACH_ID",
        "fields": [("COACH_NAME", "Name", "text"), ("AGE", "Age", "int"), ("NATIONALITY", "Nationality", "text"), ("GAME_STYLE", "Style", "text"), ("SALARY", "Salary", "money")],
        "cols": ["COACH_ID", "COACH_NAME", "AGE", "NATIONALITY", "GAME_STYLE", "SALARY"]
    };