import numpy as np
board= np.arange(1, 10)
np.random.shuffle(board)
board= board.reshape(3, 3)
emp=9
hiercy={0:[0]}

board = np.array([
    [7, 2, 4],
    [5, 9, 6],
    [8, 3, 1]
])

states={0:np.copy(board)}

def show(mat):
    for i in range(3):
        for j in range(3):
            v=mat[i][j]
            if v==9:
                v=" "
            if j!=2:
                print(v,"|",end=" ")
            else:
                print(v)
        if i!=2:
            print("----------")
    print(" ")

def show_order(parents,states):
    steps=0
    for i in parents:
        print("Step",steps)
        print(" ")
        show(states[i])
        steps+=1
        
def equal(board1,board2):
    for i in range(3):
        for j in range(3):
            if board1[i][j]!=board2[i][j]:
                return False
    return True
    
def is_vis(board,states):
    for i in states:
        if equal(board,states[i]):
            return True,i
    return False,-1
    
def next_state(c,hierchy,states,cur):
    e_i=None
    for i in range(3):
        for j in range(3):
            if states[c][i][j]==9:
                e_i=(i,j)
                break
        if e_i !=None:
            break
    next_moves=[]
    if e_i[1]>0:
        temp=np.copy(states[c])
        temp[e_i[0]][e_i[1]]=temp[e_i[0]][e_i[1]-1]
        temp[e_i[0]][e_i[1]-1]=9
        ind=None
        v=is_vis(temp,states)
        if v[0]:
            ind=v[1]
        else:
            cur[0]+=1
            ind=cur[0]
        hierchy[ind]=hierchy[c][:]
        hierchy[ind].append(ind)
        states[ind]=temp
        next_moves.append(ind)
        
    if e_i[1]<2:
        temp=np.copy(states[c])
        temp[e_i[0]][e_i[1]]=temp[e_i[0]][e_i[1]+1]
        temp[e_i[0]][e_i[1]+1]=9
        ind=None
        v=is_vis(temp,states)
        if v[0]:
            ind=v[1]
        else:
            cur[0]+=1
            ind=cur[0]
        hierchy[ind]=hierchy[c][:]
        hierchy[ind].append(ind)
        states[ind]=temp
        next_moves.append(ind)
    
    if e_i[0]>0:
        temp=np.copy(states[c])
        temp[e_i[0]][e_i[1]]=temp[e_i[0]-1][e_i[1]]
        temp[e_i[0]-1][e_i[1]]=9
        ind=None
        v=is_vis(temp,states)
        if v[0]:
            ind=v[1]
        else:
            cur[0]+=1
            ind=cur[0]
        hierchy[ind]=hierchy[c][:]
        hierchy[ind].append(ind)
        states[ind]=temp
        next_moves.append(ind)
        
    if e_i[0]<2:
        temp=np.copy(states[c])
        temp[e_i[0]][e_i[1]]=temp[e_i[0]+1][e_i[1]]
        temp[e_i[0]+1][e_i[1]]=9
        ind=None
        v=is_vis(temp,states)
        if v[0]:
            ind=v[1]
        else:
            cur[0]+=1
            ind=cur[0]
        hierchy[ind]=hierchy[c][:]
        hierchy[ind].append(ind)
        states[ind]=temp
        next_moves.append(ind)
        
    return next_moves

def idle(mat):
    for i in range(3):
        for j in range(3):
            if mat[i][j]!=(3*i+j)+1:
                return False
    return True

q=[0]
cur=[0]
f=0
while len(q)!=0:
    l=len(q)
    for i in range(l):
        if idle(states[q[i]]):
            show_order(hiercy[q[i]],states)
            print(f"\n Took {len(hiercy[q[i]])} steps")
            f=1
            break
        v=next_state(q[i],hiercy,states,cur)
        q.extend(v) #returns all next states
    if f==1:
        break
    if len(q)!=l:
        q=q[l:]
    else:
        print("Exited before finding solution")
        break
        