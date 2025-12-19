
import numpy as np
import random


class Bandit:
        
    def __init__(self, n):

        self.n = n
        self.bandits = np.zeros(n)

        for i in range(n):
            self.bandits[i] = np.random.random()

    def play(self,i):
        
        probabilite_succes = self.bandits[i]
        nombre_aleatoire = np.random.random()
        
        if nombre_aleatoire < probabilite_succes:
            resultat = 1  
        else:
            resultat = 0
        
        return resultat


class AgentBanditRandom:

    def __init__(self, n):
        
        self.n = n
        self.times = np.zeros(n)
        self.rewards = np.zeros(n)

    def play(self):

        machine_choisie = np.random.randint(0, self.n)
        return machine_choisie
    
    def reward(self,i,r):

        self.times[i]+=1
        self.times[i]+=r

    def reset(self):

        self.rewards = np.zeros(self.n)    
        self.times = np.zeros(self.n)


class JeuBandit:

    def __init__(self,bandit,agent):

        self.bandit = bandit
        self.agent =agent 
        self.rewards = [] # ici c'est par tour avant c'était par levier


    def reset(self):

        self.agent.reset()
        self.rewards = []

    def play(self, n):
        
        self.reset()

        for tour in range(n):
            
            machine = self.agent.play()
            recompense = self.bandit.play(machine)
            self.agent.reward(machine, recompense)
            self.rewards.append(recompense)


class AgentGlouton:

    
    def __init__(self, n_arms):

        self.n = n_arms
        self.nb_exploration = 20
        
        self.times = np.zeros(n_arms)
        self.rewards = np.zeros(n_arms)
        self.cpt = 0


    def play(self):

        if self.cpt < self.nb_exploration:
            machine_choisie = np.random.randint(0, self.n)

        else:
            moyennes = np.zeros(self.n)
            for i in range(self.n):
                if self.times[i] > 0:
                    moyennes[i] = self.rewards[i] / self.times[i]
                else:
                    moyennes[i] = 0.0
            machine_choisie = np.argmax(moyennes)

        
        return machine_choisie

    def reward(self, i, r):
        
        self.times[i] += 1
        self.rewards[i] += r
        self.cpt += 1

    def reset(self):

        self.times = np.zeros(self.n)
        self.rewards = np.zeros(self.n)
        self.cpt = 0


class AgentEpsilon:

    def __init__(self, n_arms, epsilon=0.2):

        self.n = n_arms
        self.epsilon = epsilon
        
        self.times = np.zeros(n_arms)
        self.rewards = np.zeros(n_arms)


    def play(self):

        if np.random.random() < self.epsilon:
            machine_choisie = np.random.randint(0, self.n)
        else:

            if np.sum(self.times) == 0:

                machine_choisie = np.random.randint(0, self.n)
            else:

                moyennes = np.zeros(self.n)

                for i in range(self.n):
                    if self.times[i] > 0:
                        moyennes[i] = self.rewards[i] / self.times[i]
                    else:
                        moyennes[i] = 0.0
                
                machine_choisie = np.argmax(moyennes)
        
        return machine_choisie    

    def reward(self, i, r):

        self.times[i] += 1
        self.rewards[i] += r


    def reset(self):

        self.times = np.zeros(self.n)
        self.rewards = np.zeros(self.n)

class AgentUCB:
    
    def __init__(self, n_arms, K=2):

        self.n = n_arms
        self.K = K
        self.times = np.zeros(n_arms)
        self.rewards = np.zeros(n_arms)
        self.cpt = 0 


    def play(self):

        if np.any(self.times == 0):

            machines_non_jouees = np.where(self.times == 0)[0]
            machine_choisie = np.random.choice(machines_non_jouees)
        else:
            moyennes = self.rewards / self.times
            
            ucb_values = np.zeros(self.n)
            for i in range(self.n):
                confidence_bound = np.sqrt(self.K * np.log(self.cpt) / self.times[i])
                ucb_values[i] = moyennes[i] + confidence_bound
            
            machine_choisie = np.argmax(ucb_values)
        
        return machine_choisie
    
    def reward(self, i, r):

        self.times[i] += 1
        self.rewards[i] += r
        self.cpt += 1
    
    def reset(self):

        self.times = np.zeros(self.n)
        self.rewards = np.zeros(self.n)
        self.cpt = 0

def regret(bandit, rewards):

    best = np.max(bandit.bandits)    
    regrets, cumul = [], 0.0
    for r in rewards:
        cumul += best - r   # regret instantané puis cumulé
        regrets.append(cumul)
    return regrets

