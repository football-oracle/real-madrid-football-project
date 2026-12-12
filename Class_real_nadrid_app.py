
class RealMadridApp:

    def __init__(self, root, connection):
        self.root = root
        self.connection = connection

        self.root.title("Real Madrid | Management System")

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        # Adjusted window size to fit the new layout properly
        window_w = min(1300, max(900, screen_w - 60))
        window_h = min(900, max(600, screen_h - 80))

        self.root.geometry(f"{window_w}x{window_h}")
        self.root.minsize(900, 600)
        self.root.configure(bg=BACKGROUND)

        self.style = tb.Style("flatly")
        self.style.configure(
            "Treeview",
            rowheight=30,
            font=("Segoe UI", 9)
        )
        self.style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 9, "bold")
        )

        self.entries = {}
        self.trees = {}
        self.current_ids = {}
        self.foot_values = []

        self.build_layout()
        self.show_dashboard()

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)
