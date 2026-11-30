<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { flour, pierog, plate, steam, bubbles } from './PierogiFood.svelte';
  import { paperTray } from './BakedGiltheadBreamFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { burner, fat, stream } from './CarbonaraFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import Skillet from './Skillet.svelte';
  import SoupVessel from './SoupVessel.svelte';
  let { step, progress:p }: { step:number; progress:number }=$props();
  const traySites=[[-56,-3,-9],[0,13,4],[55,-4,12]];
  const bowlSites=[[-30,-1,-12],[24,-3,15],[-1,8,2]];
  const bagSites=[[-18,-9,-24],[13,-13,15],[0,1,-1]];
  const potSites=[[-21,-4,-15],[19,-5,9],[-1,6,0]];
  const inBag=(i:number,small:boolean)=>small?(i===0?0:(i===1?-12:12)):bagSites[i][0];
</script>

{#snippet dumpling(a:number,size:number,ice=0,oil=0,gold=0)}
  <g transform="rotate({a}) scale({size})">
    {@render pierog(1,1,0)}
    {#if ice>0}<g opacity={ice} fill="#edf5ed" stroke="none">
      <path d="M-30 -2 Q-25 -18 -9 -22 Q-19 -15 -19 -12 L-23 -10 l-1 5 -4 .6Z M13 -18 l4 1 4 4 -5 -1Z" />
      <g transform="translate(3 -10) scale(.66)">{@render snowflake()}</g>
      <circle cx="-9" cy="-7" r="1.7" /><circle cx="18" cy="-4" r="1.3" />
    </g>{/if}
    {#if gold>0}<g opacity={gold}><path d="M-21 -4 Q-18 -14 -6 -16 Q2 -19 11 -15 Q19 -14 22 -6 Q16 -4 10 -6 Q4 -3 -3 -6 Q-9 -3 -14 -5Z" fill="#c68c47" stroke="none" /><path d="M-16 -7 l3 -2 m8 -4 4 -.6 m8 3 2 1" stroke="#a46a37" stroke-width="2" /></g>{/if}
    {#if oil>0}<path opacity={oil} d="M-18 -8 q6 -6 15 -7 m5 -.6 3.2 .4 m7 12 3 -.8" stroke="#fff6d0" stroke-width="2.7" fill="none" />{/if}
  </g>
{/snippet}
{#snippet freezer()}
  <g stroke="#627f89" stroke-width="1.7">
    <rect x="157" y="27" width="132" height="148" rx="8" fill="#abbfc3" />
    <rect x="163" y="32" width="119" height="124" rx="4.5" fill="#d5e5e3" />
    <path d="M166 37 l11 9 h92 l10 -9 M166 151 l11 -9 h92 l10 9" fill="none" stroke="#91acb3" />
    <rect x="176" y="46" width="94" height="96" rx="2" fill="#a8c8d1" stroke="#97b6be" />
    <path d="M166 38 h112 l-8 9 -3 8 -4 -6 -9 2 -3 -5 -8 2 -5 -3 -9 2 -8 -2 -5 5 -7 -3 -6 1 -4 -4 -8 4 -5 -3Z" fill="#e6f4f2" stroke="#c6dede" stroke-width="1" />
    <path d="M169 76 h107 l2 4 H166Z M169 131 h107 l2 4 H166Z" fill="#e3f2ef" stroke="#819ea6" />
    <path d="M177 66 h37 l-3 9 h-30Z" fill="#87aebc" stroke="#74919b" /><path d="M179 65 l4 -5 6 1 1 3 4 -6 7 1 2 4 4 -4 6 3 -1 4Z" fill="#d6efef" />
    <path d="M285 31 l21 9 v121 l-21 -9Z" fill="#d6e5e3" /><path d="M289 41 l12 6 v100 l-12 -4Z" fill="#bcd1d4" />
    <g transform="translate(241 62) scale(.88)">{@render snowflake()}</g>
    <path d="M167 164 h43 m19 0 h42" fill="none" stroke="#7f99a1" />
  </g>
{/snippet}
{#snippet bagBack(sealed:number)}
  <path d="M-42 {-55+sealed*2} Q-10 {-66+8*sealed} 39 -56 L43 -7 L47 7 Q47 12 38 13 Q-1 17 -38 13 Q-48 12 -46 7 L-41 -8Z" fill="#c2dad9" fill-opacity=".67" stroke="#76999d" stroke-width="1.5" />
  <path d="M-41 -55 Q-3 {-44-9*sealed} 39 -56" fill="none" stroke="#85b1b5" stroke-width="1.5" />
{/snippet}
{#snippet bagFront(sealed:number)}
  <path d="M-41 -53 Q-2 {-43-10*sealed} 39 -54 L40 -8 L46 8 Q0 20 -45 10 L-40 -8Z" fill="#dcf3ed" fill-opacity=".20" stroke="#77989c" stroke-width="1.35" />
  <path d="M-40 -51 Q-1 {-41-10*sealed} 39 -52" fill="none" stroke="#69a5ab" stroke-width="3.5" />
  <path d="M-40 -55 Q-1 {-46-9*sealed} 39 -56" fill="none" stroke="#d5eddf" stroke-width="2" />
  <path d="M-35 -40 l2 19 m0 6 1 5 m58 10 8 -7" fill="none" stroke="#e9f8ee" stroke-width="2.1" />
  <rect x={-43+79*sealed} y={-54-2*sealed} width="8" height="6" rx="1" fill="#477d87" stroke="#49717a" stroke-width="1" />
{/snippet}
{#snippet rawTray()}
  {@const inside=ease(p,.58,.84)}
  {@const cold=ease(p,.82,.98)}
  {@const cx=mix(166,224,inside)}
  {@const cy=mix(129,105,inside)}
  {@const scale=mix(.78,.35,inside)}
  <g opacity={inside}>{@render freezer()}</g>
  {#if inside<1}<g transform="translate(81 60) scale(.54) translate(-160 -122)" opacity={1-inside}>{@render board()}{@render flour()}</g>{/if}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-160 -118)">{@render paperTray()}</g>
  {#each traySites as [x,y,a],i (x)}
    {@const move=ease(p,.03+i*.105,.30+i*.105)}
    <g transform="translate({mix(81+(i-1)*32,cx+x*scale,move)} {mix(60+(i===1?4:-2),cy+y*scale,move)-29*Math.sin(move*Math.PI)})">
      {@render dumpling(a,mix(.51,.77*scale,move),cold)}
    </g>
  {/each}
{/snippet}
{#snippet rawIntoBag()}
  {@const close=ease(p,.53,.70)}
  {@const store=ease(p,.72,.95)}
  {@const x=mix(212,224,store)}
  {@const y=mix(142,120,store)}
  {@const size=mix(1.16,.83,store)}
  <g opacity={store}>{@render freezer()}</g>
  {#if store<1}<g transform="translate(79 123) scale(.56) translate(-160 -118)" opacity={1-store}>{@render paperTray()}</g>{/if}
  <g transform="translate({x} {y}) scale({size})">{@render bagBack(close)}</g>
  {#each traySites as [tx,ty,a],i (tx)}
    {@const f=part(p,.035+i*.105,.31+i*.105)}
    {@const lift=ease(f,0,.62)}
    {@const drop=ease(f,.63,1)}
    <g transform="translate({mix(79+.56*tx,x+bagSites[i][0]*size,lift)} {mix(mix(123+.56*ty,57,lift)-29*Math.sin(lift*Math.PI),y+size*bagSites[i][1],drop)})">
      {@render dumpling(mix(a,bagSites[i][2],f),mix(.44,.55*size,f),1)}
    </g>
  {/each}
  <g transform="translate({x} {y}) scale({size})">{@render bagFront(close)}</g>
{/snippet}
{#snippet oiled(bagging:boolean)}
  {@const toss=part(p,.17,bagging?.42:.58)}
  {@const jump=Math.sin(toss*2*Math.PI)**2}
  {@const tip=-11*Math.sin(toss*4*Math.PI)}
  {@const oil=ease(p,.045,.18)}
  {@const shift=bagging?ease(p,.42,.55):ease(p,.65,.95)}
  {@const store=bagging?ease(p,.81,.97):shift}
  {@const x=mix(158,bagging?75:217,shift)}
  {@const y=mix(126,bagging?117:115,shift)-8*jump}
  {@const scale=mix(1.06,bagging?.74:.46,shift)}
  {#if bagging}<g opacity={store}>{@render freezer()}</g>
  {:else}<g opacity={shift}>{@render fridge()}</g>{/if}
  <g transform="translate({x} {y}) rotate({tip}) scale({scale})" opacity={bagging?1-store:1}>{@render bowl()}
    <ellipse rx={21*Math.sqrt(oil)} ry={4*Math.sqrt(oil)} fill="#d0b369" stroke="none" opacity={.8*(1-toss)} />
  </g>
  {#if p<.21}<g transform="translate(0 5)">{@render oilBottle(part(p,0,.66))}</g>{/if}
  {#if bagging}
    {#each [0,1] as b (b)}
      {@const cx=mix(173+87*b,199+45*b,store)}
      {@const cy=mix(143+b*7,122+b*4,store)}
      {@const bs=mix(.88,.52,store)}
      {@const close=ease(p,.727,.82)}
      <g transform="translate({cx} {cy}) scale({bs})" opacity={ease(p,.39,.5)}>{@render bagBack(close)}</g>
    {/each}
  {/if}
  {#each bowlSites as [dx,dy,a],i (dx)}
    {@const b=i===0?0:1}
    {@const cx=mix(173+87*b,199+45*b,store)}
    {@const cy=mix(143+b*7,122+b*4,store)}
    {@const bs=mix(.88,.52,store)}
    {@const f=bagging?part(p,.48+i*.055,.64+i*.055):0}
    {@const across=ease(f,0,.61)}
    {@const down=ease(f,.60,1)}
    {@const sx=x+(dx*Math.cos(tip*Math.PI/180)-dy*Math.sin(tip*Math.PI/180))*scale+jump*(i-1)*7}
    {@const sy=y+scale*(dy*Math.cos(tip*Math.PI/180)+dx*Math.sin(tip*Math.PI/180))-jump*(10+i*2)}
    <g transform="translate({mix(sx,cx+inBag(i,true)*bs,across)} {mix(mix(sy,62,across)-14*Math.sin(Math.PI*across),cy+(b?bagSites[i][1]:0)*bs,down)})">
      {@render dumpling(a+Math.sin(toss*4*Math.PI)*(i-1)*18,mix(.63*scale,.55*bs,f),bagging?store:0,oil*(.3+.7*toss))}
    </g>
  {/each}
  {#if bagging}
    {#each [0,1] as b (b)}
      <g transform="translate({mix(173+b*87,199+b*45,store)} {mix(143+b*7,122+b*4,store)}) scale({mix(.88,.52,store)})" opacity={ease(p,.39,.5)}>{@render bagFront(ease(p,.727,.82))}</g>
    {/each}
  {:else}
    {@const cover=ease(p,.57,.72)}
    <g transform="translate({x} {y-(1-cover)*35}) scale({scale})" opacity={cover}><ellipse rx="71" ry="17.5" fill="#cbe3db" fill-opacity=".40" stroke="#749c9a" stroke-width="2.8" /><path d="M-53 -4 q18 -8 40 -8" fill="none" stroke="#e6f1e7" /></g>
  {/if}
{/snippet}
{#snippet coolBath()}
  {@const t=part(p,.035,.68)*3}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const grab=ease(f,0,.17)}
  {@const across=ease(f,.18,.64)}
  {@const drop=ease(f,.62,.77)}
  {@const back=ease(f,.79,1)}
  {@const src=potSites[n]}
  {@const next=potSites[Math.min(2,n+1)]}
  {@const dest=bowlSites[n]}
  {@const xx=mix(mix(83+.81*src[0],232+.92*dest[0],across),83+.81*next[0],back)}
  {@const yy=mix(mix(114+.81*src[1]-17*(1-grab),123+.92*dest[1],across)-36*Math.sin(across*Math.PI)-11*(1-drop)*across,114+.81*next[1]-17,back)}
  {@const cool=ease(p,.68,.98)}
  <g transform="translate(83 115) scale(.81) translate(-160 -112)">{@render burner(160,168,.36)}<SoupVessel fill="#a1c8c8" />{@render bubbles(p,.48)}</g>
  <g transform="translate(83 92)">{@render steam(p,.6)}</g>
  <g transform="translate(232 123) scale(.92)">{@render bowl()}<ellipse rx="64" ry="14" fill="#b9dbe1" stroke="#8eb8c2" stroke-width=".8" /></g>
  {#each potSites as [x,y,a],i (x)}
    {#if i>n || (i===n && f<.17)}<g transform="translate({83+x*.81} {114+y*.81})">{@render dumpling(a,.44)}</g>{/if}
    {#if i<n || (i===n && f>=.77)}<g transform="translate({232+.92*bowlSites[i][0]} {123+.92*bowlSites[i][1]})" opacity=".79">{@render dumpling(bowlSites[i][2],.54)}</g>{/if}
  {/each}
  {#if p<.73}<g transform="translate({xx} {yy+2}) rotate({-17*drop*(1-back)}) scale(.79)" opacity={1-ease(p,.67,.73)}>{@render slotted()}</g>{/if}
  {#if f>=.17 && f<.77}<g transform="translate({xx} {yy})">{@render dumpling(mix(src[2],dest[2],across),mix(.44,.54,across))}</g>{/if}
  <g transform="translate(232 122)" opacity={Math.min(1,t)*.68}><path d="M-48 3 q19 4 34 1 m25 1 q21 3 37 -1" stroke="#e3f3ed" fill="none" stroke-width="1.5" /></g>
  <g transform="translate(232 102)">{@render steam(p,(1-cool)*.42*ease(p,.19,.61))}</g>
{/snippet}
{#snippet drainBath()}
  {@const t=part(p,0,.8)}
  {@const empty=ease(t,.20,.75)}
  {@render basin()}
  {#if t<1}<g transform={tipPose(t,132,62,49,71)}>{@render bowl()}<ellipse rx={64*(1-empty)} ry={14*(1-empty)} fill="#b6d6dc" stroke="none" /></g>{/if}
  {@render stream('M132 62 Q147 77 161 108',.18,.79,t,'#a8cfd5',6.3)}
  {@render stream('M132 63 Q145 75 159 108',.18,.79,t,'#d7e8e4',1.8)}
  <g transform="translate(171 106)">{@render colander()}</g>
  {#each bowlSites as [dx,dy,a],i (dx)}<g transform={feedPose(t,132,62,49,dx/45,dy/12,i/2,171+dx,106+dy)}>{@render dumpling(a,.58)}</g>{/each}
  {#each [-25,-12,1,16] as dx,i (dx)}
    <path d="M0 -3 q-3 4 -1 5 q4 1 1 -5Z" transform="translate({171+dx} {151+17*((p*5+i*.24)%1)**2})" fill="#a3ced6" stroke="none" opacity={ease(p,.23,.33)-ease(p,.72,.96)} />
  {/each}
{/snippet}
{#snippet reheat()}
  <!-- Pan-frying is one of the alternatives; show thawed cooked dumplings, not raw dough boiling again. -->
  {@const t=part(p,.26,.68)}
  {@const oil=ease(p,.14,.29)}
  {@const hot=ease(p,.52,.86)}
  {@const toss=part(p,.69,.92)}
  {@const hop=Math.sin(Math.PI*toss)}
  {@render burner(146,170,.68*ease(p,.18,.39))}
  <g transform="translate(0 {-8*hop}) rotate({-5*hop} 146 120)"><Skillet />{@render fat(oil,.22)}</g>
  {#if p<.33}{@render oilBottle(part(p,.09,.83))}{/if}
  {#if t<1}
    <g transform={tipPose(Math.min(t,.81),131,72,43,67)} opacity={1-ease(t,.81,1)}>{@render plate()}</g>
  {/if}
  {#each bowlSites as [dx,dy,a],i (dx)}
    {@const release=part(t,.24+i*.18,.43+i*.18)}
    <g transform="{feedPose(t,131,72,43,dx/36,dy/12,i/2,146+dx*1.7,120+dy*1.65)} translate(0 {-hop*(27+i*3)}) rotate({a+6*hop}) scale(1 {Math.max(.13,Math.abs(Math.cos(toss*Math.PI)))})">
      {@render dumpling(0,mix(.45,.8,release),0,.45+.25*hot,toss>.5?ease(toss,.5,.87):0)}
    </g>
  {/each}
  <g transform="translate(152 94)">{@render steam(p,.64*hot)}</g>
{/snippet}

{#if step===24}{@render rawTray()}
{:else if step===25}{@render rawIntoBag()}
{:else if step===29 || step===32}{@render oiled(step===32)}
{:else if step===30}{@render coolBath()}
{:else if step===31}{@render drainBath()}
{:else if step===33}{@render reheat()}{/if}
