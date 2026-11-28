
import numpy as np
import pandas as pd
import pickle
import time

from numba import njit, prange
from data import new_df as df
from scipy.stats import norm
import os


@njit #Did a blunder here added parallel where the prices are calcculted sequentially 
def stock_price(S0,r,q,sigma_yearly,T_N,sim,t,experiment,mu):
    dt=T_N/t
    Z=np.random.standard_normal((sim,t,experiment)).astype(np.float32)+mu/np.sqrt(t)
    log_returns=(r-q-0.5*sigma_yearly**2)*dt+sigma_yearly*np.sqrt(dt)*Z
    x=np.zeros_like(log_returns)
    for i in range(t):
       if i!=0:
        x[:,i,:]=x[:,i-1,:]+log_returns[:,i,:]
       else:
        x[:,i,:]=log_returns[:,i,:]
        
       
    S=S0*np.exp(x) 
        
    return S,Z

@njit
def Radon_ratio(Z,kind='VMC',mu=0):
    if kind=='VMC' or mu==0:
        return np.ones_like(Z)
    inter=-(mu*Z/np.sqrt(Z.shape[1]))+mu**2/(2*Z.shape[1])
    LR=np.zeros_like(Z)
    for i in range(inter.shape[1]):
        if i==0:
            LR[:,i,:]+=inter[:,i,:]
        else:
            LR[:,i,:]=LR[:,i-1]+inter[:,i,:]
    return np.exp(LR)


@njit
def european_MC(S0,S,moneyness,LR):  
    strike=S0*moneyness
    terminal_price=S[:,-1,:]
    terminal_payout=np.maximum(terminal_price[:,:,None]-strike[None,None,:],0)
    RN_ratio=LR[:,-1,:]
    payout=terminal_payout*RN_ratio[:,:,None]
    return payout
    
 
def discount(X,r,T):
    return X*np.exp(-r*T)

def BS(S0,r,q,sigma_yearly,T_N,moneyness):
    K=S0*moneyness
    d1=(-np.log(moneyness)+(r-q+0.5*sigma_yearly**2)*T_N)/(sigma_yearly*np.sqrt(T_N))
    d2=d1-np.sqrt(T_N)*sigma_yearly
    c=(
        S0 * np.exp(-q * T_N) * norm.cdf(d1)
        - K * np.exp(-r * T_N) * norm.cdf(d2)
    )
    return c
    

    
X=df[df['T']==df['T'].max()].iloc[0,:]
print(X)

# VMC 
start_VMC=time.time()
S_VMC,Z_VMC=stock_price(X['underlying_close_x'],X['r'],0,X['rolling_sigma'],X['T'],
            250000,252,25,0)
Radon_ratio_VMC=Radon_ratio(Z_VMC,'VMC')
price_VMC=european_MC(X['underlying_close_x'],S_VMC,np.array([1,1.2,1.4,1.6,1.8]),Radon_ratio_VMC)

VMC_mean=price_VMC.mean(axis=0).mean(axis=0)
VMC_SE=price_VMC.mean(axis=0).std(axis=0)/np.sqrt(25)
end_VMC=time.time()-start_VMC
# Importance Sampling

means_list=[]
se_list=[]
mu_list=[]
start_IS=time.time()
# for j in range(12,40):
S_IS,Z_IS=stock_price(X['underlying_close_x'],X['r'],0,X['rolling_sigma'],X['T'],
            100000,252,25,25/np.sqrt(252))
Radon_ratio_IS=Radon_ratio(Z_IS,'not VMC',25/np.sqrt(252))
price_IS=european_MC(X['underlying_close_x'],S_IS,np.array([1,1.2,1.4,1.6,1.8]),Radon_ratio_IS)
means_list.append(np.round(price_IS.mean(axis=0).mean(axis=0),4))
se_list.append(np.round(price_IS.mean(axis=0).std(ddof=1,axis=0)/np.sqrt(25),4))
mu_list.append(25/np.sqrt(252))
end_IS=time.time()-start_IS
moneyness=np.array([1,1.2,1.4,1.6,1.8])

# Black-Scholes benchmark price
 
c=BS(X['underlying_close_x'],X['r'],0,X['rolling_sigma'],X['T'],moneyness)
   
# import matplotlib.pyplot as plt
# for i,row in enumerate(np.array(se_list).T):
#     plt.plot(mu_list,row,label=moneyness[i])
#     plt.scatter(mu_list[np.argmin(row)],np.min(row))
#     plt.legend()
# plt.show()

optimal_index=np.argmin(np.array(se_list),axis=0)
print(discount(np.array(means_list)[optimal_index,np.arange(5)],X['r'],X['T']),discount(VMC_mean,X['r'],X['T']),c)      
print(discount(np.array(se_list)[optimal_index,np.arange(5)],X['r'],X['T']),discount(VMC_SE,X['r'],X['T']))    

discounted_mean_IS=discount(np.min(np.array(means_list).T,axis=1),X['r'],X['T'])
discounted_se_IS=discount(np.min(np.array(se_list).T,axis=1),X['r'],X['T'])
discounted_mean_VMC=discount(VMC_mean,X['r'],X['T'])
discounted_se_VMC=discount(VMC_SE,X['r'],X['T'])

print(f'[{discounted_mean_IS-1.96*discounted_se_IS},{discounted_mean_IS+1.96*discounted_se_IS}]')
print(f'[{discounted_mean_VMC-1.96*discounted_se_VMC},{discounted_mean_VMC+1.96*discounted_se_VMC}]')
print(c,end_VMC,end_IS)

folder = 'Monte_Carlo_Results'
os.makedirs(folder, exist_ok=True)
np.save(os.path.join(folder,'VMC_price.npy'),discounted_mean_VMC)
np.save(os.path.join(folder,'IS_price.npy'),discounted_mean_IS)
np.save(os.path.join(folder,'IS_SE.npy'),discounted_se_IS)
np.save(os.path.join(folder,'VMC_SE.npy'),discounted_se_VMC)
np.save(os.path.join(folder,'BS_price.npy'),c)
np.save(os.path.join(folder,'end_VMC.npy'),end_VMC)
np.save(os.path.join(folder,'end_IS.npy'),end_IS)






