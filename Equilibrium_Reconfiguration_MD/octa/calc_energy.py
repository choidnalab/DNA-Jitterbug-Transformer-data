import json
import numpy as np
import matplotlib.pyplot as plt
import scienceplots
import os
import shutil
import time


def get_interaction_energies(filename, nts_o_i):
    energy = np.loadtxt(filename, comments='#')
    energy_traj = []
    # id1 id2 energy terms are in the following order FENE BEXC STCK NEXC HB CRSTCK CXSTCK DH total
    i_col1 = np.isin(energy[:, 0], nts_o_i)
    i_col2 = np.isin(energy[:, 1], nts_o_i)
    av_energy = np.sum(energy[np.logical_and(
        i_col1, i_col2)][:, 2:], axis=0)/len(nts_o_i)

    return av_energy


def get_interaction_energies_all_nts(filename, nts_o_i):
    energy = np.loadtxt(filename, comments='#')
    i_col1 = np.isin(energy[:, 0], nts_o_i)
    i_col2 = np.isin(energy[:, 1], nts_o_i)
    energy = energy[np.logical_and(i_col1, i_col2)]
    nt_energies = np.zeros((len(nts_o_i), 9))  # 9 energy components
    for i in energy:
        ind1, ind2 = i[0:2].astype(int)
        nt_energies[ind1] += i[2:]
        nt_energies[ind2] += i[2:]
    # id1 id2 energy terms are in the following order FENE BEXC STCK NEXC HB CRSTCK CXSTCK DH total
    return (nt_energies)


# jack nts scaffold and staple
jacks = np.loadtxt('../jacks.txt', comments='#', delimiter=',')
# removing jack nts, what remainsis cubo without jack scaffold
nts = np.setdiff1d(np.arange(28417), jacks)
# nts=np.arange(28417)  # use all nts #28417
components = np.array(['FENE', 'BEXC', 'STCK', 'NEXC',
                       'HB', 'CRSTCK', 'CXSTCK', 'DH', 'TOTAL'])

energy_traj = []

# remove old energy trajectory file if exists
if os.path.exists('av_energy_traj.dat'):
    os.remove('av_energy_traj.dat')

# append av_energy to trajectory file
counter = 0


av_energy_all_nts = np.zeros((28417, 9))  # all nts, 9 energy components

while len(os.listdir('energies')) > 1:
    # sort by time step
    if len(os.listdir('energies')) > 2:
        file_list = sorted(os.listdir('energies'),
                           key=lambda x: int(x.split('_')[1]))[:-2]  # skip the last two files as they might be partially written
    else:
        file_list = sorted(os.listdir('energies'),
                           key=lambda x: int(x.split('_')[1]))  # end of simulation edge case

    for j in file_list:
        counter += 1
        efile = f'energies/{j}'
        energy_t = get_interaction_energies(efile, nts)
        energy_all_nts = get_interaction_energies_all_nts(
            efile, np.arange(28417))  # all nts

        av_energy_all_nts += energy_all_nts

        with open('av_energy_traj.dat', 'a+') as f:
            f.write(f"{' '.join(energy_t.astype(str))}\n")

        os.remove(efile)

        if counter % 500 == 0:
            e_arr = np.loadtxt('av_energy_traj.dat')
            e_arr = np.average(e_arr, axis=0)

            # plot instantaneous average interaction energies
            with plt.style.context(['nature']):
                fsize = 18
                order = np.argsort(-e_arr[0:-1])
                plt.figure(figsize=(5, 5))
                plt.plot(components[0:-1][order],
                         e_arr[order]/e_arr[-1], marker='x')
                plt.ylabel(
                    '%$\Delta$E Contribution', fontsize=fsize)
                plt.xticks(rotation=45, fontsize=fsize)
                plt.yticks(fontsize=fsize)
                plt.tight_layout()
                plt.savefig('average_interaction_energies.png',
                            dpi=400, bbox_inches='tight')
                plt.close()

            # save average interaction energies for all nts
            np.savetxt(f'av_energies/average_interaction_energies_all_nts_{counter}.dat',
                       av_energy_all_nts/counter)

    time.sleep(15)  # wait for new energy files
