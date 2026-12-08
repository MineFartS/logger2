# Copyright (c) 2026 Phil Hunt

from advsetuptools import cpp_ext, cpp_lib, setup, update_submodule

update_submodule('headers', force=True)

headers = cpp_lib("headers/hook.py")

setup(

    cpp_ext("logger2/_log.cpp", headers),

)

