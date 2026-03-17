# Jitterbug data
The following repository contains the design and simulation files for the [DNA Jitterbug](https://www.biorxiv.org/content/10.1101/2025.10.21.683790v1) paper.

## Contents
- [Jitterbug data](#jitterbug-data)
  - [Contents](#contents)
  - [Experimental Data](#experimental-data)
  - [Design](#design)
  - [Staple Optimization](#staple-optimization)
  - [Equilibrium and Reconfiguration Simulations](#equilibrium-and-reconfiguration-simulations)
  - [Free energy Simulations](#free-energy-simulations)
  - [VMMC Simulations](#vmmc-simulations)



## Experimental Data
The experimental data for the main figures including fluorescence, gel and counting statistics have been deposited into this [excel](Experimental_Data/Source_data.xlsx) document.
## Design
The cadnano and scadnano files are available in the [Design](Design) folder. The scadnano file also contains the scaffold and staple sequences used for the experiment. 

## Staple Optimization
Since the origami was a dual scaffold design, minimization of sequence interference was necessary to improve staple yield. This was done by choosing a rotational shift of the scaffold such that the staples had minimum interference (~ 11nts). The code and a sample output of the chosen sequence used in experiments have been [provided](Staple_Optimization).

## Equilibrium and Reconfiguration Simulations
The configuration and topology files for the structures are included in the [MD](Equilibrium_Reconfiguration_MD) for the cuboctahedral and octahedral states respectively. Reconfiguration simulations were done by deleting the jack staples from the octahedral state and running MD simulation. For simplicity, the jack staples were moved to the end of the topolgy file to aid easy addition and deletion. Energy analysis was performed by printing the pairwise interaction energies broken down into respective components and looking at the differences in average energies per particle in the cuboctahedral and octahedral states. 

## Free energy Simulations
Umbrella sampling simulations were carried with the help of the following [github repository](https://github.com/mlsample/hairygami_umbrella_sampling/). While the simulations were run for 5 replicas, this folder contains the initial files and the order parameter nts and initial configurations for the cuboctahedral, single square octahedral and two-triangle subunit respectively. For all the simulations, the order parameter was varied between 4-75 simulation units over 100 windows. Multiple replicas were performed to ensure convergence and estimate error. This replicas need the above mentioned package to be installed for running the notebooks attached.

## VMMC Simulations
VMMC simulations were done by unzipping the first 10 base pairs of the double helix under planar confinement subject to a 6pN force. The input files for these simulations are in the this [folder](Jack_stabilization). 7 replicas were performed for each window to quanitfy error.
