import sys
input = sys.stdin.readline

T=int(input())

for _ in range(T):
    p_x,p_y,q_x,q_y,r_x,r_y,s_x,s_y=map(int,input().split())


#PとQの垂直二等分線とRとSの垂直二等分線が交点を持てば良い
#垂直二等分線の傾きが異なる、または垂直二等分線が一致する
        
    #垂直二等分線の傾きが定義できない場合
    if (p_x==q_x) or (r_x==s_x):
        #傾きが異なるならOK
        if not((p_x==q_x) and (r_x==s_x)):
            print('Yes')
        #傾きが同じとき、中点のy座標が同じなら垂直二等分線は一致でOK
        elif (p_y+q_y)==(r_y+s_y):
            print('Yes')
        #そうでないならNo
        else:
            print('No')

    #傾きが異なるときOK
    elif (p_x-q_x)*(r_y-s_y)!=(p_y-q_y)*(r_x-s_x):
        print('Yes')

    #傾きが同じとき、垂直二等分線が一致する、すなわち中点を結んだ線と2点の傾きの積が-1

    #中点を結んだ式の傾きが定義できない場合    
    elif p_x+q_x==r_x+s_x:
        #2点を結ぶ線の傾きが0なら直交するのでOK,そうでないならNo
        if p_y==q_y or ((p_x+q_x==r_x+s_x) and(p_y+q_y==r_y+s_y)):
            print('Yes')
        else:
            print('No')
            
    #中点を結んだ線と2点の傾きの積が-1ならOK、そうでないならNo
    elif (p_y-q_y)*(p_y+q_y-r_y-s_y)==(q_x-p_x)*(p_x+q_x-r_x-s_x):
        print('Yes')
    else:
        print('No')
