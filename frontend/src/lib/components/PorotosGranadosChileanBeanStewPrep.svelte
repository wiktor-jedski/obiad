<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, spoon, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { cube } from './RoastedPumpkinWithFetaFood.svelte';
  import { cornDefs } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { squash, contour, half, seeds, bananaPepper, pepperBit, basil, basilBit, kernel } from './PorotosGranadosChileanBeanStewFood.svelte';
  let {step, progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const herbs=[0,1,2,3,4,5,6,7], chops=[0,1,2,3,4,5,6,7,8];
  const slices=[-49,-33,-17,-1,15,31,47,63,70];
  const strips=[[-40,-16,0,64],[-16,0,-69,69],[0,16,-69,69],[16,38,0,64]];
  const seedRows=[-1,1];
  const kernels=Array.from({length:52},(_,i)=>({col:i%13,row:Math.floor(i/13),i}));
</script>

{#snippet choppedAromatic(kind:'pepper'|'basil',t:number)}
  {@const isPepper=kind==='pepper'}
  {@const n=part(t,.23,.78)*8}
  {@const current=Math.min(7,Math.floor(n))}
  {@const f=n-current}
  {@const count=Math.min(8,Math.floor(n+.5))}
  {@const spread=ease(t,.80,1)}
  {@const pitch=isPepper?11.2:10}
  {@const left=isPepper?-41:-40}
  {@render board()}
  {#if isPepper && spread>0}<g transform="translate(162 {184-51*spread}) scale(.57 .51)" opacity={spread}>{@render bowl()}</g>{/if}
  <g transform="translate(160 118)">
    <defs><clipPath id="{id}-{kind}-rest"><rect x={count?left+count*pitch:-55} y="-29" width="115" height="60" /></clipPath>
      <clipPath id="{id}-{kind}-score"><rect x="-45" y="-23" width={93*ease(t,.035,.20)} height="46"/></clipPath>
    </defs>
    {#if count<8}
      <g clip-path="url(#{id}-{kind}-rest)">
        {#if isPepper}{@render bananaPepper()}{:else}{@render basil()}{/if}
        <g clip-path="url(#{id}-{kind}-score)" fill="none" stroke={isPepper?'#b39a43':'#355f37'} stroke-width="1.1"><path d={isPepper?'M-33 -5 Q-11 0 8 1 T36 -4':'M-32 -4 Q-5 -7 30 -3 M-29 5 Q-5 2 28 5'}/></g>
      </g>
    {/if}
    {#each herbs as i (i)}
      {#if i<count}
        {@const settle=ease(n,i+.5,i+.83)}
        {#each [-1,0,1] as r (r)}
          {@const dx=left+(i+.50)*pitch-5*settle}
          {@const dy=r*(5+4*settle)+(i%2)*2}
          <g transform="translate({mix(dx,2+dx*.70,isPepper?spread:0)} {mix(dy,13+dy*.50,isPepper?spread:0)}) rotate({(i%3-1)*15+r*13}) scale({isPepper?1-.22*spread:1})">
            {#if isPepper}{@render pepperBit(i+r)}{:else}{@render basilBit(i+r)}{/if}
          </g>
        {/each}
      {/if}
    {/each}
    {#if t>0 && t<.23}
      <ChefKnife transform="translate({mix(-35,36,ease(t,.035,.20))} {-4-15*(1-ease(t,0,.035))}) rotate(-8) scale(.71) translate(48 22)" />
    {:else if t>=.23 && t<.86}
      {@const down=ease(f,.06,.50)-ease(f,.55,.85)}
      <g opacity={1-ease(t,.77,.86)}><ChefKnife transform="translate({left+pitch*(1+current+ease(f,.83,1)*(current<7?1:0))} {-7+25*down}) rotate(-106) scale(.61) translate(48 22)" /></g>
    {/if}
  </g>
{/snippet}

{#snippet aromatics()}
  {#each [0,1,2] as job (job)}
    {@const zoom=job===0?1-ease(p,.265,.35):job===1?ease(p,.265,.35)-ease(p,.61,.695):ease(p,.61,.695)}
    {@const t=job===0?part(p,0,.265):job===1?part(p,.35,.61):part(p,.695,.98)}
    <g transform="translate({mix(57+105*job,157,zoom)} {mix(45,122,zoom)}) scale({mix(.38,.96,zoom)}) translate(-160 -117)">
      {#if job===0}
        <OnionPrep action="dice" progress={t}/>
      {:else}{@render choppedAromatic(job===1?'pepper':'basil',t)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet peelSquash()}
  {@const t=4*part(p,.05,.92)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <g transform="translate(148 114)">
    <clipPath id="{id}-skin">
      {#each strips as s,i (s)}
        {@const stroke=ease(t-i,.07,.70)}
        {@const edge=stroke===0?-77:stroke===1?75:mix(s[2],s[3],stroke)}
        <rect x={edge} y={s[0]} width={76-edge} height={s[1]-s[0]} />
      {/each}
    </clipPath>
    {@render squash(true)}<g clip-path="url(#{id}-skin)">{@render squash(false)}</g>
    {#each strips as s,i (s)}
      {@const move=ease(t-i,.07,.70)}
      {@const drop=ease(t-i,.69,.97)}
      {@const x=mix(s[2],s[3],move)}
      {@const y=(s[0]+s[1])/2}
      {#if move>0}<g transform="translate({mix(x,67-i*29,drop)} {mix(y,38+(i%2)*9,drop)}) rotate({-14*move+25*drop})">
        <path d="M0 0 q{-9*move} {-16*move} {-21*move} {-5*move} t{-19*move} {-1*move} l{2*move} {5*move} q{8*move} {8*move} {18*move} {-1*move} T0 0Z" fill="#d9ad76" stroke="#a77b51" stroke-width="1.2" />
      </g>{/if}
    {/each}
    {#if p<.96}
      {@const move=ease(f,.07,.70)}
      {@const reset=ease(f,.72,1)}
      {@const s=strips[k]}
      {@const next=strips[Math.min(3,k+1)]}
      <g transform="translate({mix(mix(s[2],s[3],move),next[2],k<3?reset:0)} {mix((s[0]+s[1])/2,(next[0]+next[1])/2,k<3?reset:0)-12*Math.sin(Math.PI*reset)-12*(1-ease(p,.02,.05))}) rotate(-81) scale(1.19)" opacity={1-ease(p,.90,.96)}>{@render peeler()}</g>
    {/if}
  </g>
{/snippet}

{#snippet halveAndScoop()}
  {@const cut=ease(p,.07,.32)}
  {@const open=ease(p,.32,.49)}
  <g transform="translate(0 -38) scale(1 1.23)">{@render board()}</g>
  <g transform="translate(135 114)">
    <defs><clipPath id="{id}-shape"><path d={contour}/></clipPath></defs>
    {#if open===0}
      {@render squash(true)}
      <path d="M-64 0 H{mix(-64,69,cut)}" clip-path="url(#{id}-shape)" fill="none" stroke="#bc722b" stroke-width="2" />
    {:else}
      {#each seedRows as side (side)}
        <g transform="translate(0 {side*28*open})">
          {#if open<1}<clipPath id="{id}-side-{side}"><rect x="-75" y={side<0?-37:0} width="150" height="37"/></clipPath>
            <g opacity={1-open} clip-path="url(#{id}-side-{side})">{@render squash(true)}</g>{/if}
          <g transform="scale(1 {.70*open})">{@render half()}</g>
        </g>
      {/each}
    {/if}
    {#if p<.42}<ChefKnife transform="translate({mix(-65,67,cut)+27*ease(p,.32,.42)} {-20*(1-ease(p,.015,.07))-58*ease(p,.32,.42)}) rotate(-7) scale(.85) translate(48 22)" />{/if}
  </g>
  {#if open>0}
    <g transform="translate(259 142) scale(.45 .47)" opacity={open}>{@render bowl()}</g>
    {#each seedRows as side,i (side)}
      {@const t=part(p,.51+.23*i,.735+.23*i)}
      {@const dip=ease(t,.04,.30)}
      {@const take=ease(t,.34,.81)}
      {@const empty=ease(t,.81,.94)}
      {@const y=114+side*28*open}
      {@const x=mix(172,254+7*i,take)}
      {@const sy=mix(y,132,take)-39*Math.sin(Math.PI*take)}
      {#if t>0 && t<1}<g transform="translate({x+17*(1-dip)} {sy-29*(1-dip)-18*empty}) rotate({18*empty}) scale(.93)" opacity={ease(t,0,.05)-ease(t,.94,1)}>{@render spoon()}</g>{/if}
      <g transform="translate({x} {sy+(10-i*2)*empty}) rotate({-15*take}) scale({mix(.99,.52,take)} {open*mix(.64,.42,take)})">{@render seeds()}</g>
    {/each}
  {/if}
{/snippet}

{#snippet squashCubes()}
  {@const n=9*part(p,.26,.70)}
  {@const k=Math.min(8,Math.floor(n))}
  {@const f=n-k}
  {@const done=Math.min(9,Math.floor(n+.5))}
  {@const tip=ease(p,.72,.84)}
  {@const slope=Math.tan(11*tip*Math.PI/180)}
  <g transform="translate({-35*tip} {-55*tip}) skewY({11*tip}) translate(0 -38) scale(1 1.23)">{@render board()}</g>
  {#each seedRows as side (side)}
    <g transform="translate({mix(365,256+side*9,tip)} {146+side*28})">{@render measuringCup(0)}</g>
  {/each}
  <g transform="translate(135 114)">
    <defs><clipPath id="{id}-half-rest"><rect x={done?slices[done-1]:-72} y="-40" width="145" height="80" /></clipPath><clipPath id="{id}-flesh"><path d={contour}/></clipPath></defs>
    {#each seedRows as side,j (side)}
      <g transform="translate(0 {side*28})">
        {#if done<9}<g transform="scale(1 .70)" clip-path="url(#{id}-half-rest)">
          {@render half()}
          <g clip-path="url(#{id}-flesh)" fill="none" stroke="#bd732d" stroke-width="1.7">
            {#each [-8,8] as y,r (y)}<path d="M-64 {y} H{mix(-64,69,ease(p,.012+(2*j+r)*.059,.055+(2*j+r)*.059))}"/>{/each}
          </g>
        </g>{/if}
        {#each chops as i (i)}
          {#if i<done}
            {@const release=ease(n,i+.5,i+.84)}
            {@const x=slices[i]-(i===8?3.5:8)}
            {#each (i<4?[-.5,.5]:i===8?[0]:[-1,0,1]) as row,r (row)}
              {@const slide=ease(p,.77+(8-i)*.008,.86+(8-i)*.008)}
              {@const fall=ease(p,.86+(8-i)*.008,.93+(8-i)*.008)}
              {@const bx=mix(135+x-5*release-(8-i)*1.1*release,275+8*side,slide)}
              {@const by=row*(9+4*release)+slope*bx-55*tip}
              {@const landed=20-((i<4?i*2:8+(i-4)*3)+r)}
              {@const layer=landed<5?0:1+Math.floor((landed-5)/4)}
              {@const tx=256+side*9+(layer?((landed-5)%4-1.5)*8:(landed-2)*6)}
              {@const ty=49-9*layer}
              <g transform="translate({mix(bx-35*tip,tx,fall)-135} {mix(by,ty,fall*fall)}) scale({mix(i===8?.50:.72,.45,fall)} {mix(.68,.46,fall)})">{@render cube()}</g>
            {/each}
          {/if}
        {/each}
      </g>
    {/each}
    {#if p<.26}
      {@const passes=part(p,0,.236)*4}
      {@const k=Math.min(3,Math.floor(passes))}
      {@const f=passes-k}
      <ChefKnife transform="translate({mix(-64,69,ease(f,.19,.93))-133*ease(f,.93,1)*(k<3?1:0)} {(k<2?-28:28)+(k%2?5.6:-5.6)-12*(1-ease(f,0,.17))}) rotate(-11) scale(.65) translate(48 22)" />
    {:else if p<.74}
      {@const down=ease(f,.04,.50)-ease(f,.54,.84)}
      <g opacity={1-ease(p,.69,.74)}><ChefKnife transform="translate({mix(slices[k],slices[Math.min(k+1,8)],ease(f,.84,1))} {34+14*down}) rotate(-106) scale(1.12) translate(48 22)" /></g>
    {/if}
  </g>
  {#if tip>0}
    {#each seedRows as side (side)}
      <g transform="translate({mix(365,256+side*9,tip)} {146+side*28})" opacity=".36">{@render measuringCup(0)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet stripCob()}
  {@const t=4*part(p,.035,.94)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const travel=ease(f,.12,.79)}
  <g transform="translate(40 43) scale(.36) translate(-160 -112)">
    {@render burner(160,172,.48)}<SoupVessel fill="#d9a158" />
    <g transform="translate(160 112) scale(.673 .61) translate(-146 -120)">{@render cover(0,.7)}</g>
    {@render steam(141,84,p)}
  </g>
  {@render board()}{@render cornDefs(id)}
  {#each [0,1] as cob (cob)}
    {@const cx=111+100*cob}
    {@const cup=cob?244:73}
    {@const passes=t-2*cob}
    <g transform="translate({cx} 97) rotate(-90) scale(1.09)">
      <path d="M-49 -3 l7 -5 Q-1 -14 32 -7 Q47 -4 46 1 Q44 12 0 11 Q-27 12 -44 8 l-6 -2Z" fill="#e5c392" stroke="#a88b62" stroke-width="1.6" />
      {#each kernels as s (s.i)}<ellipse cx={-42+s.col*6.9} cy={(s.row-1.5)*4.3} rx="2.3" ry="1.35" fill="#cbab7c" stroke="none" />{/each}
      <clipPath id="{id}-left-{cob}"><rect x="-54" y="-17" width={108*(1-ease(passes-1,.12,.79))} height="17.4" /></clipPath>
      <clipPath id="{id}-right-{cob}"><rect x="-54" y="0" width={108*(1-ease(passes,.12,.79))} height="17" /></clipPath>
      <g clip-path="url(#{id}-left-{cob})"><use href="#{id}-ear" /></g><g clip-path="url(#{id}-right-{cob})"><use href="#{id}-ear" /></g>
    </g>
    <g transform="translate({cup} 176)">{@render measuringCup(0)}</g>
    {#each kernels as s (s.i)}
      {@const pass=s.row>=2?0:1}
      {@const cut=ease(passes-pass,.12,.79)}
      {@const origX=-43+7.13*s.col}
      {@const cleared=54-108*cut}
      {#if origX>=cleared}
        {@const fall=ease(origX-cleared+22*ease(passes-pass,.79,.96),0,17)}
        {@const index=pass*26+(12-s.col)*2+s.row%2}
        {@const tx=cup-13+4.4*(index%7)}
        {@const ty=194-5.3*Math.floor(index/7)}
        <g transform="translate({mix(cx+(s.row-1.5)*6.7,tx,fall)} {mix(97-1.09*origX,ty,fall*fall)}) rotate({s.col%3*9*fall}) scale({.85-.24*fall})">{@render kernel(s.i)}</g>
      {/if}
    {/each}
    {#if passes>0}<g transform="translate({cup} 176)" opacity=".36">{@render measuringCup(0)}</g>{/if}
  {/each}
  {#if p<.98}
    {@const reset=ease(f,.80,1)}
    {@const cx=111+100*Math.floor(k/2)+(k%2?-8:8)}
    {@const next=Math.min(3,k+1)}
    {@const x=mix(cx,111+100*Math.floor(next/2)+(next%2?-8:8),reset)}
    {@const y=97-54*1.09+108*1.09*travel*(1-(k<3?reset:0))}
    <g opacity={1-ease(p,.92,.98)}><ChefKnife transform="translate({x} {y}) rotate(-15) scale(.78) translate(24 9)" /></g>
  {/if}
{/snippet}

{#if step===1}{@render aromatics()}{:else if step===2}{@render peelSquash()}{:else if step===3}{@render halveAndScoop()}{:else if step===4}{@render squashCubes()}{:else if step===10}{@render stripCob()}{/if}
