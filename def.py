

def main():
    dsn = f"{DB_HOST}:{DB_PORT}/{DB_SERVICE}"

    try:
        connection = oracledb.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            dsn=dsn
        )

    except oracledb.Error as error:
        temp = tk.Tk()
        temp.withdraw()

        messagebox.showerror(
            "Oracle Connection Error",
            f"Could not connect to Oracle.\n\n{error}"
        )

        temp.destroy()
        return

    root = tb.Window(themename="flatly")

    app = RealMadridApp(root, connection)

    root.mainloop()


if __name__ == "__main__":
    main()
