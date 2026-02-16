class Reporter:
    def __init__(self):
        self.file = open("report.html", "w")
        self.file.write("<h1>Playwright Login Test Report</h1><hr>")

    def log(self, test_name, result):
        color = "green" if result == "PASS" else "red"
        self.file.write(f"<p><b>{test_name}</b>: <span style='color:{color}'>{result}</span></p>")

    def close(self):
        self.file.close()
