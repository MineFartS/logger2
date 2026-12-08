# Copyright (c) 2026 Phil Hunt

from advsetuptools import cpp_ext, setup, update_submodule, include_dirs

update_submodule('headers', force=True, remote=True)

include_dirs.append('headers')

setup(

    cpp_ext("logger2/_log.cpp"),

)

