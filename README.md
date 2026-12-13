# Python functions and modules

Short exercises from my first Python coursework. Each script runs on its own with Python 3 and the standard library. Some prompts and comments are in Latvian.

## Try the factorial example

```sh
python rekursivais_faktorials.py
```

Enter `5` and press **Enter**. The script prints `120`. The [recursive function](rekursivais_faktorials.py) multiplies the current number by the factorial of the number before it, stopping at `1`. Use a small, non-negative integer.

## More examples

| Topic | What to run | What to look for |
| --- | --- | --- |
| Return values | [the_max_of_two_values.py](the_max_of_two_values.py) | Compare two pairs of numbers. The larger values are `3` and `50`. |
| Importing a function | [my_module_demo2.py](my_module_demo2.py) | Run a greeting and read the version from [mymodule.py](mymodule.py). |
| User input | [my_module_2_test.py](my_module_2_test.py) | Enter two integers to pass them to a function in [my_module2.py](my_module2.py). |
| Module execution | [module_using_name.py](module_using_name.py) and [test_name.py](test_name.py) | Compare running a file directly with importing it. |
| Command-line arguments | [module_using_sys.py](module_using_sys.py) | Run `python module_using_sys.py one two` to see the arguments and module search path. |
