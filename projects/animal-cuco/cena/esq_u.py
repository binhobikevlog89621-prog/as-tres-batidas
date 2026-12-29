s=open('k.html').read()
i=s.index('// ============ PREDADOR');j=s.index('const bri=');k=s.index('// ============ CAMARÃO XERIFE')
h=s[:i].replace("dados('k/',{c:'#ffd23c',k:'#d0a8ff',g:'#8fe4ff'})","dados('u/',{m:'#ffb8dc',c:'#a8b8ff',b:'#ffd23c'})").replace('g.F=(','g.bo=bo;g.sm=sm;g.F=(')
open('u.html','w').write(h+s[j:k]+open('u_novo.js').read())
