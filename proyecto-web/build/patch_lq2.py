# Liquidity map: a big, continuous heat field like the CoinGlass heat map (the levels spread into a glow, no blocky stripes),
# taking most of the width, with the bars and the cumulative lines at the right. Same data as before.
# Runs after patch_photos.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:100]); s=s.replace(old,new)

rep('hw=Math.round(iw*(nar?.2:.22))','hw=Math.round(iw*(nar?.46:.58))')
rep('<stop offset="0" stop-color="#fff" stop-opacity=".15"/>','<stop offset="0" stop-color="#fff" stop-opacity=".45"/>')
a=s.index("""s+='<g mask="url(#lqmask)" clip-path="url(#lqclip)"><g filter="url(#lqblur)">';""")
endmark="""s+='</g></g>';"""
b=s.index(endmark,a)+len(endmark)
NEW="""s+='<g mask="url(#lqmask)" clip-path="url(#lqclip)">';
 var sig=Math.max(m.pr*.0016,(hi2-lo2)/150),Imax=0,rws=[];
 for(var yy=pT;yy<pT+ph;yy+=2){var pp=hi2-(yy-pT)/ph*(hi2-lo2),II=0;all.forEach(function(x){var dd=(pp-x.p)/sig;II+=x.v*Math.exp(-dd*dd/2)});rws.push([yy,II]);if(II>Imax)Imax=II}
 rws.forEach(function(r){var q=r[1]/(Imax||1);if(q<.015)return;s+='<rect x="'+x0+'" y="'+r[0]+'" width="'+hw+'" height="2.4" fill="'+lqHeat(Math.pow(q,.6))+'" opacity="'+Math.min(1,.3+q*1.1).toFixed(2)+'"/>'});
 s+='</g>';"""
s=s[:a]+NEW+s[b:]
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('liquidity heat patch OK',len(s))
