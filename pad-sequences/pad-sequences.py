import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here

    #Code for post padding
    N =10000
    n_sequence = 1000
    print(seqs)
    if seqs !=[]:
        L = max_len if max_len!=None else (max(len(seq) for seq in seqs) )
        print(L)
        if len(seqs)<= N:
            for i in range(0, len(seqs)):
                if L > len(seqs[i]) and len(seqs[i])<=n_sequence :
                   print(len(seqs[i]))
                   padding_needed = max(0, L- len(seqs[i]))
                   print(padding_needed)
                   for j in range(0, padding_needed):
                     seqs[i].append(pad_value)
                elif L< len(seqs[i]) and len(seqs[i])<=n_sequence:
                    #truncation_needed = max(0, len(seqs[i])- L)
                    seqs[i]=seqs[i][0:L]
                else: 
                    seqs[i] = seqs[i]
        print(seqs)

        return np.array(seqs,dtype= int)
    else:
        return np.zeros((0,0), dtype=int)
    
    
    
    
    
    pass