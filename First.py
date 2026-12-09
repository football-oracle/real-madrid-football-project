from tkinter import ttk, messagebox
from datetime import datetime, date
import ttkbootstrap as tb
import oracledb

db_user, db_password = "madrid", "1212"

db_host, db_port, db_service = "localhost", 1522, "orcl"



navy, blue, gold, white, bg, text = "#1A252C", "#007BFF", "#F39C12", "#FFFFFF", "#F4F7F6", "#333333"
danger, success = "#E74C3C", "#2ECC71"
