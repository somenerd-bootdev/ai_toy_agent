from functions.get_file_content import get_file_content

result_lorem = get_file_content("calculator", "lorem.txt")
print(result_lorem)
result_main = get_file_content("calculator", "main.py")
print(result_main)
result_calc = get_file_content("calculator", "pkg/calculator.py")
print(result_calc)
result_bin = get_file_content("calculator", "/bin/cat") 
print(result_bin)
result_pkg = get_file_content("calculator", "pkg/does_not_exist.py")
print(result_pkg)