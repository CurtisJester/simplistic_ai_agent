# test_get_files_info.py
#
from functions.get_files_info import get_files_info


print("Results for the current directory:")
print(get_files_info("calculator", "."))
print("Results for the 'pkg' directory:")
print(get_files_info("calculator", "pkg"))
print("Results for the '/bin' directory:")
print(get_files_info("calculator", "/bin"))
print("Results for the '../' directory:")
print(get_files_info("calculator", "../"))
