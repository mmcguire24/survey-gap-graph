import sys, runpy, os
s = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.dirname(s)); sys.argv = sys.argv[1:]
runpy.run_path(s, run_name='__main__')
