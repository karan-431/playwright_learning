from tests.login_tests import execute_test
from utils.reporter import Reporter

reporter = Reporter()

# Running 5 test cases

execute_test("TC1_Valid_Login", "student", "Password123", reporter)
execute_test("TC2_Invalid_Username", "wrong", "Password123", reporter)
execute_test("TC3_Invalid_Password", "student", "wrong", reporter)
execute_test("TC4_Empty_Fields", "", "", reporter)
execute_test("TC5_Only_Username", "student", "", reporter)

reporter.close()

print("✅ All tests executed. Open report.html to view results.")
