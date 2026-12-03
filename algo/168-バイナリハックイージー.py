s=list(input())

editor=[]

for s_i in s:
    if s_i=='0':
        editor.append('0')
    if s_i=='1':
        editor.append('1')
    if s_i=='B' and len(editor)!=0:
        editor.pop()
print(*editor,sep='')
