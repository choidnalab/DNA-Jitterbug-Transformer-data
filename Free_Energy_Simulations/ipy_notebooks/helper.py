import json
import os
import numpy as np

# modifiying force file to add planar force
def add_planar_constrains(folder, filename):
    for k in os.listdir(folder):
        fname = folder+'/%s/forces.json' % (k)

        with open(fname) as fp:
            Json_force = json.load(fp)

        with open(filename) as fp:
            Json_force_planar = json.load(fp)
        # merge force files
        testjson = Json_force | Json_force_planar

        testjson = json.dumps(testjson, indent=4)

        with open(fname, 'w') as fp:
            fp.write(testjson)



# Adding multiple symmetric Order parameters to force file
def modify_forces_and_observables(folder,op_points):
    # op_points type list, this replaces existing op points with that input to func
    arr = op_points
    arr = [np.array(k) for k in arr]
    arr = [arr[j:j+2] for j in np.arange(0, len(op_points), 2)]

# Modifying forces
    for k in os.listdir(folder):
        fname = folder+'/%s/forces.json' % (k)

        with open(fname) as fp:
            json_force = json.load(fp)

        new_forces = {}
        for ind, i in enumerate(arr):
            test = list(json_force.values())[0].copy()
            # test=copy.copy(observables['output']['cols'][0])
            gp1 = 'Jack_Force_a_%d' % (ind)
            a, b = i
            a = ','.join(a.astype(str))
            b = ','.join(b.astype(str))
            test['group_name'] = gp1
            test['com_list'] = a
            test['ref_list'] = b

            new_forces[gp1] = test.copy()

            gp2 = 'Jack_Force_b_%d' % (ind)
            print(a)
            print(b)
            test['group_name'] = gp2
            test['com_list'] = b
            test['ref_list'] = a
            new_forces[gp2] = test.copy()

            testjson = json.dumps(new_forces, indent=4)

            with open(fname, 'w') as fp:
                fp.write(testjson)

# Modifying Observables
    for k in os.listdir(folder):
        fname = folder+'/%s/observables.json' % (k)
        # Read the observables.json file
        with open(fname, 'r') as file:
            observables = json.load(file)

        new_dists = []
        for i in arr:
            test = observables['output']['cols'][0]
            # test=copy.copy(observables['output']['cols'][0])
            a = ', '.join(i[0].astype(str))
            b = ', '.join(i[1].astype(str))
            test['particle_1'] = a
            test['particle_2'] = b
            new_dists.append(test.copy())

            print(a)
            print(b)

        observables['output']['cols'] = new_dists
        with open(fname, 'w') as file:
            json.dump(observables, file, indent=4)

    return None

