import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
R5 = os.path.abspath(os.path.join(ROOT, '..'))
PIPE = os.path.join(R5, 'sandbox/fields/list_experiments/pipeline')
sys.path.insert(0, PIPE); sys.path.insert(0, HERE)
DATA = os.path.join(R5, 'seed/data')
RESULTS = os.path.join(ROOT, 'results')
ACCG = {'main': os.path.join(DATA, 'accg15_main.csv'), 'replication': os.path.join(DATA, 'accg15_replication.csv')}
JS = {1: 4, 2: 3, 3: 4, 4: 3, 5: 4}
ITEMS = {1: 'nuclear', 2: 'transport', 3: 'spanish_family', 4: 'muslim_teachers', 5: 'cnn'}
