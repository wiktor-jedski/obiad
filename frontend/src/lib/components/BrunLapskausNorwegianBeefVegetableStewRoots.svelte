<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { whole, chunk, type Root } from './BrunLapskausNorwegianBeefVegetableStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stalkRows=[76,96,116,136];
  const stalks=['carrot','parsleyRoot'] as const;
  const potatoXs=[85,159,233];
  const stalkEdges=[-2,28,63,101,143];
  const cuts=[0,1,2,3];
  const swedeCols=[-45,-16,15,46], swedeRows=[-40,-12,12,40];
  const celeriacCols=[-52,-26,0,26,52], celeriacRows=[-44,-14,14,44];
  const potatoCols=[-37,-11,11,37], potatoRows=[-24,0,24];
  const lanes=[0,1,2,3,4];
  function skinColor(kind:Root,n:number) {return kind==='swede'?(n%3===0?'#9b7581':'#c6a066'):kind==='celeriac'?'#ad926d':kind==='potato'?'#ad8559':kind==='carrot'?'#cc793a':'#bda681';}
</script>

{#snippet peelBulb(kind:Root,t:number,tag:string,rx:number,ry:number)}
  {@const passes=5*t}
  {@render whole(kind,t===0)}
  {#each lanes as j (j)}
    {@const f=passes-j}
    {@const sweep=ease(f,.06,.75)}
    {@const x=rx*(-1+(j+.5)*.4)}
    {@const h=ry*Math.sqrt(1-(x/rx)**2)}
    {@const y=mix(-h-5,h+5,sweep)}
    {@const drop=ease(f,.75,.98)}
    {#if t>0 && sweep<1}
      <clipPath id="{id}-{tag}-skin{j}"><rect x={x-rx*.2-.2} y={sweep===0?-ry-3:y} width={rx*.4+.4} height={ry*2+9}/></clipPath>
      <g clip-path="url(#{id}-{tag}-skin{j})">{@render whole(kind,true)}</g>
    {/if}
    {#if sweep>0}
      <g transform="translate({mix(x,rx*.83+j*3,drop)} {mix(y,ry*.65+j*2.7,drop)}) rotate({-14+52*drop+j*4}) scale({Math.min(1,rx/43)} {sweep*Math.min(1,ry/35)})">
        <path d="M-3 -1 Q-9 -6 -5 -10 Q2 -13 -1 -17 Q-4 -21 0 -25 Q-1 -21 4 -18 Q9 -13 1 -8 Q-1 -6 3 -2 L3 1Z" fill={skinColor(kind,j)} stroke="#937650" stroke-width=".9" />
      </g>
    {/if}
    {#if f>=0 && f<1 && t>0}
      <g transform="translate({x} {y-16*(1-ease(f,0,.06)+ease(f,.77,1))}) rotate(-8) scale(.93)" opacity={1-ease(f,.83,1)}>{@render peeler()}</g>
    {/if}
  {/each}
{/snippet}

{#snippet cubeBulb(kind:Root,t:number,tag:string,xs:number[],ys:number[])}
  {@const nx=xs.length-1}
  {@const ny=ys.length-1}
  {@const clock=t*(ny+nx-2)}
  {@const pass=Math.min(ny+nx-3,Math.floor(clock))}
  {@const f=clock-pass}
  {@const across=pass<ny-1}
  {@const top=ys[0]-15}
  {@const bottom=ys[ny]+(ny-1)*4+2}
  {@const left=xs[0]-1}
  {@const right=xs[nx]+1}
  {@const cross=pass-(ny-1)}
  {@const rowsCut=Math.min(ny-1,Math.floor(clock+.30))}
  <defs><g id="{id}-{tag}-whole">{@render whole(kind,false)}</g></defs>
  {#each ys.slice(0,rowsCut+1) as y,r (y)}
    {@const gap=ys.slice(1,r+1).reduce((sum,_,j)=>sum+4*ease(clock-j,.7,.95),0)}
    {@const h=(r===rowsCut?ys[ny]:ys[r+1])-y}
    {@const contact=.08+.64*(ys[r+1]+r*4-top)/(bottom-top)}
    {@const cut=Math.max(0,Math.floor(clock-(ny-1)+1-contact))}
    {@const done=cut>=nx-1?nx:cut}
    {#if done<nx}
      <clipPath id="{id}-{tag}-row{r}"><rect x={xs[done]} {y} width={right-xs[done]} height={h}/></clipPath>
      <g transform="translate(0 {gap})"><use href="#{id}-{tag}-whole" clip-path="url(#{id}-{tag}-row{r})"/></g>
    {/if}
    {#each xs.slice(0,done) as x,c (x)}
      {@const free=ease(clock,ny-1+Math.min(c,nx-2)+contact,ny-1+Math.min(c,nx-2)+contact+.19)}
      {@const w=xs[c+1]-x}
      {@const corner=(c===0 || c===nx-1) && (r===0 || r===ny-1)}
      <g transform="translate({x+w/2+(c-nx+1)*5*free} {y+h/2+gap+(ny/2-r-.5)*(corner?3:1.5)}) scale({Math.min(w/23,1.14)*(corner?.84:1)} {Math.min(h/22,1.12)*(corner?.81:1)})">{@render chunk(kind,c+r)}</g>
    {/each}
  {/each}
  {#if t>0 && t<1}
    {@const swing=ease(f,.78,1)}
    {@const k=Math.max(0,cross)}
    {@const reverse=kind==='celeriac'}
    {@const x=across?mix(reverse?left:right,reverse?right:left,ease(f,.07,.70)):mix(xs[k+1],xs[Math.min(nx-1,k+2)],swing)}
    {@const y=across?ys[pass+1]+pass*4-12*(1-ease(f,0,.07)+swing):mix(top,bottom,part(f,.08,.72))-(bottom-top)*swing}
    <g opacity={Math.min(1,t*48)*(1-ease(f,.78,.99))}><ChefKnife transform="translate({x} {y}) rotate({across?(reverse?-116:-64):-104}) scale(.51) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet peelStalk(kind:'carrot'|'parsleyRoot',t:number,tag:string)}
  {@render whole(kind,false)}
  {#each [0,1] as half (half)}
    {@const f=t*2-half}
    {@const sweep=ease(f,.06,.75)}
    {@const x=mix(142,-3,sweep)}
    {@const y=(half?1:-1)*(.5+7*Math.max(0,x)/140)}
    {@const drop=ease(f,.75,.98)}
    {#if sweep<1}
      <clipPath id="{id}-{tag}-skin{half}"><rect x="-3" y={half?0:-22} width={Math.max(0,x+3)} height="22.2" /></clipPath>
      <g clip-path="url(#{id}-{tag}-skin{half})">{@render whole(kind,true)}</g>
    {/if}
    {#if sweep>0}
      <g transform="translate({mix(x,half?27:4,drop)} {mix(y,half?22:14,drop)})"><path d="M0 0 q8 6 16 1 t16 2 q5 4 11 -1" stroke={skinColor(kind,half)} stroke-width="3.6" pathLength="1" stroke-dasharray="{sweep} 2" fill="none" /></g>
    {/if}
    {#if f>=0 && f<1 && t>0}<g transform="translate({x} {y-6*(1-ease(f,0,.06)+ease(f,.78,1))}) rotate(76) scale(1.05)" opacity={1-ease(f,.8,1)}>{@render peeler()}</g>{/if}
  {/each}
{/snippet}

{#snippet stalkGroup(kind:'carrot'|'parsleyRoot',x:number,slits:number,cross:number)}
  <defs><g id="{id}-{kind}">{@render whole(kind,false)}</g></defs>
  {#each stalkRows as y,r (y)}
    {@const tip=mix(57,277,ease(slits-r,.05,.73))}
    {@const slitX=Math.max(stalkEdges[0],Math.min(stalkEdges[4],(tip-x)/.72))}
    <g transform="translate({x} {y}) scale(.72 .58)">
      {#if slitX<stalkEdges[4]}
        <clipPath id="{id}-{kind}{r}-intact"><rect x={slitX} y="-22" width={stalkEdges[4]-slitX} height="44"/></clipPath>
        <use href="#{id}-{kind}" clip-path="url(#{id}-{kind}{r}-intact)"/>
      {/if}
      {#each [0,1] as side (side)}
        {@const boundary=y+(side?11:1)}
        {@const contact=.08+.64*(boundary-65)/86}
        {@const cut=Math.max(0,Math.floor(cross+1-contact))}
        {@const done=cut>=3?4:cut}
        {@const offset=(side?2:-2)*ease(slitX,stalkEdges[0],stalkEdges[4])}
        {#if done<4 && slitX>stalkEdges[done]}
          <clipPath id="{id}-{kind}{r}-{side}"><rect x={stalkEdges[done]} y={side?0:-22} width={slitX-stalkEdges[done]} height="22.05"/></clipPath>
          <g transform="translate(0 {offset})"><use href="#{id}-{kind}" clip-path="url(#{id}-{kind}{r}-{side})"/></g>
        {/if}
        {#each cuts.slice(0,done) as c (c)}
          {@const w=stalkEdges[c+1]-stalkEdges[c]}
          {@const release=Math.min(c,2)+contact}
          {@const free=ease(cross,release,release+.19)}
          {@const size=.57+.17*c}
          <g transform="translate({stalkEdges[c]+w/2+((c-3)*3+(side?1:-1)*w*.15)*free} {offset+(side?1:-1)*(2.5+c)}) scale({size} {1.12*size})">{@render chunk(kind,c+r)}</g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if cross>0 && cross<3}
    {@const j=Math.min(2,Math.floor(cross))}
    {@const f=cross-j}
    <g opacity={1-ease(f,.82,1)}><ChefKnife transform="translate({x+.72*mix(stalkEdges[j+1],stalkEdges[Math.min(3,j+2)],ease(f,.78,1))} {65+86*(part(f,.08,.72)-ease(f,.78,1))}) rotate(-103) scale(.45) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===8 || step===9}
  <!-- Paired boards keep the small waxy swede distinct from the knobbly celeriac. -->
  <g transform="translate(-13 19) scale(.59 .87)">{@render board()}</g>
  <g transform="translate(83 121) scale(1.0 .9)">
    {#if step===8}{@render peelBulb('swede',part(p,.015,.48),'swede',46,41)}
    {:else}{@render cubeBulb('swede',part(p,.015,.48),'swede',swedeCols,swedeRows)}{/if}
  </g>
  <g transform="translate(147 19) scale(.58 .87)">
    {@render board()}
    <g transform="translate(150 119) scale(1.32 1.08)">
      {#if step===8}{@render peelBulb('celeriac',part(p,.485,.97),'celeriac',52,45)}
      {:else}{@render cubeBulb('celeriac',part(p,.485,.97),'celeriac',celeriacCols,celeriacRows)}{/if}
    </g>
  </g>
{:else}
  <g transform="translate(-3 -30) scale(1.02 1.24)">{@render board()}</g>
  {#if step===12}
    {#each stalks as kind,g (kind)}
      {#each stalkRows as y,r (y)}
        {@const index=g*4+r}
        <g transform="translate({g?174:58} {y}) scale(.72 .58)">{@render peelStalk(kind,part(p,.015+index*.077,.092+index*.077),kind+r)}</g>
      {/each}
    {/each}
    {#each potatoXs as x,i (x)}<g transform="translate({x} 165) scale(.72 .60)">{@render peelBulb('potato',part(p,.632+i*.112,.744+i*.112),'tuber'+i,37,24)}</g>{/each}
  {:else if step===13}
    {@const slits=4*part(p,.025,.26)}
    {@render stalkGroup('carrot',58,slits,3*part(p,.265,.47))}
    {@render stalkGroup('parsleyRoot',174,slits,3*part(p,.475,.68))}
    {#if slits>0 && slits<4}
      {@const j=Math.floor(slits)}
      {@const f=slits-j}
      <g opacity={1-ease(f,.78,.98)}><ChefKnife transform="translate({mix(57,277,ease(f,.05,.73))} {stalkRows[j]-12*(1-ease(f,0,.05)+ease(f,.78,1))}) scale(-.40 .40) translate(48 22)" /></g>
    {/if}
    {#each potatoXs as x,i (x)}<g transform="translate({x} 163) scale(.72 .60)">{@render cubeBulb('potato',part(p,.685+i*.097,.782+i*.097),'tuber'+i,potatoCols,potatoRows)}</g>{/each}
  {/if}
{/if}
