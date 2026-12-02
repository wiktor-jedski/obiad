<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { burner, wok } from './KitchenWok.svelte';
  import { shallot } from './ChickenParmentierFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { flour } from './SaltPepperSquidFood.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ring, sprinkle } from './KoshariFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[[97,124,151],[110,138]];
  const centers=[111,232];
  const edges=[-34,-25,-17,-9,-1,7,15,23,33];
  const bands=edges.slice(0,-1);
  const rings=sites(32), dust=sites(29), groups=[0,1,2,3];
  const oilX=198, oilY=131, s=.72;
  const trayX=66, trayY=100;
  const panSite=(i:number)=>[oilX+41*rings[i].x,oilY+7*rings[i].y];
  const traySite=(i:number)=>[trayX+32*rings[i].x,trayY+8*rings[i].y];
</script>

{#snippet rawSlice(rx:number,ry:number)}
  <ellipse {rx} {ry} fill="#f1d9df" stroke="#9b637a" stroke-width="1.3"/>
  <ellipse rx={.61*rx} ry={.75*ry} fill="none" stroke="#bf8fa3" stroke-width="1"/>
{/snippet}

{#snippet sliceBulbs()}
  {@const t=14*part(p,.035,.945)}
  {@const n=Math.min(13,Math.floor(t))}
  {@const f=t-n}
  {@const cutX=(k:number)=>centers[Math.floor(k/7)]+edges[1+k%7]}
  {@render board()}
  <defs>
    <g id="{id}-bulb" transform="scale(1.37 .86)">{@render shallot()}</g>
    {#each bands as x,i (x)}<clipPath id="{id}-band{i}"><rect {x} y="-17" width={edges[i+1]-x} height="34"/></clipPath>{/each}
  </defs>
  {#each rows as row,h (row)}
    {#each row as y (y)}
      {#each bands as left,j (left)}
        {@const at=h*7+Math.min(j,6)+.06+.55*(y+10-75)/87}
        {@const free=ease(t,at,at+.15)}
        {@const mid=(left+edges[j+1])*.5}
        {@const radius=4+6*Math.sin(Math.PI*(j+.5)/8)}
        <g transform="translate({centers[h]+(j-6)*4*free} {y+1.5*free})">
          {#if free<1}<use href="#{id}-bulb" clip-path="url(#{id}-band{j})" opacity={1-free}/>{/if}
          {#if free>0}<g opacity={free} transform="translate({mid} 0) rotate({-9*free})" stroke-width="1.1">
            {@render rawSlice(2.8+1.15*free,radius)}
          </g>{/if}
        </g>
      {/each}
    {/each}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.945,.99)}><ChefKnife transform="translate({mix(cutX(n),cutX(Math.min(13,n+1)),ease(f,.80,1))} {75+87*(part(f,.06,.61)-ease(f,.65,.82))}) rotate(-104) scale(.53) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet pan(x:number,y:number,k:number,oil:number,heat:number)}
  <g transform="translate({x} {y}) scale({k})">
    <g transform="translate(-144 -120)">{@render burner(heat)}</g>
    {@render wok(oil)}
  </g>
{/snippet}
{#snippet fizz(x:number,y:number,k:number,energy:number)}
  {#if energy>0}<g transform="translate({x} {y}) scale({k})" opacity={energy} fill="#fff1b8" fill-opacity=".32" stroke="#ffecaa" stroke-width="1.3">
    {#each [-12,-6,2,10,14] as dx,i (dx)}
      {@const rise=(p*9+i*.37)%1}
      <ellipse cx={dx} cy={(i%2?3:-3)-3.4*rise} rx={1+1.7*rise} ry={.7+rise} opacity={Math.sin(Math.PI*rise)}/>
    {/each}
  </g>{/if}
{/snippet}
{#snippet heating()}
  {@const pour=.31*part(p,.015,.39)}
  {@const level=ease(pour,.063,.20)}
  {@const heat=ease(p,.28,.53)}
  {@const lower=ease(p,.55,.69)}
  {@const release=ease(p,.69,.79)}
  {@const x=137-35*(1-lower)}
  {@const y=117-54*(1-lower)}
  {@render pan(144,120,1,level,heat*.83)}
  {@render oilBottle(pour)}
  <!-- Cross section: the allowed depth occupies only the bottom third of the wok. -->
  <g transform="translate(64 45)" opacity={1-ease(p,.51,.62)}>
    <path d="M-36 -14Q-32 19 0 21Q30 19 36 -14" fill="#515d5d" stroke="#dfddd0"/>
    {#if level>0}<path d="M{-23*Math.sqrt(level)} {19-9*level}Q0 {24+level} {23*Math.sqrt(level)} {19-9*level}Z" fill="#e9c368" stroke="#d5b060"/>{/if}
    <path d="M-32 9H33" stroke="#eee3bb" stroke-dasharray="3 3" fill="none" stroke-width="1.2"/>
    <text x="38" y="12" font-size="12" fill="#f4e6c6" stroke="none">⅓</text>
    <text x="0" y="-3" text-anchor="middle" font-size="12" fill="#fff1cf" stroke="none">5 cm</text>
  </g>
  {#if p>.48}<g opacity={ease(p,.48,.54)}>
    <g transform="translate({x} {y}) rotate(-12) scale(.70)"><path d="M-12 -1Q2 7 12 -3Q4 10 -6 5Q-10 3 -12 -1Z" fill="#e9c6cc" stroke="#b58394"/></g>
    {@render fizz(x,y,.91,ease(p,.68,.71))}
    {#if release<1}<g transform="translate({x+16*release} {y-28*release}) scale(.7)" opacity={1-release}>{@render tongs(release)}</g>{/if}
  </g>{/if}
{/snippet}
{#snippet flouring()}
  {@const load=part(p,.025,.32)}
  {@const toss=part(p,.33,.62)}
  {@const coat=ease(toss,.12,.87)}
  {@const lift=ease(p,.63,.77)}
  {@const shake=ease(p,.75,.80)-ease(p,.93,.97)}
  {@const dx=shake*6*Math.sin(p*130)}
  {@const cy=134-37*lift}
  {@const bowlY=134-4*Math.sin(toss*4*Math.PI)}
  <g transform="translate(168 {bowlY}) scale(1.28 .96)">{@render bowl()}{@render flour(0)}</g>
  {#if load<1}<g transform={tipPose(load,130,73,45,86)}>{@render plate()}</g>{/if}
  <!-- The mesh basket is nested in the flour during tossing. Lift it clear before shaking. -->
  <g transform="translate({168+dx} {cy-(1-lift)*4*Math.sin(toss*4*Math.PI)}) scale(.93 .76)">{@render sieve()}
    <g transform="scale(.82 .68)" opacity={1-lift}>{@render flour(0)}</g>
  </g>
  {#each rings as r (r.i)}
    {@const leap=Math.abs(Math.sin(toss*2*Math.PI))*(13+r.i%4*3)}
    {@const x=168+41*r.x+dx+7*Math.sin(toss*2*Math.PI)*r.y}
    {@const y=cy+6*r.y-3-leap}
    <g transform="{feedPose(load,130,73,45,r.x,r.y,r.i/31,x,y)} rotate({r.angle*.44+37*Math.sin(toss*2*Math.PI)}) scale(.61 .57)">
      {#if coat<1}<g opacity={1-coat}>{@render rawSlice(13,6.6)}</g>{/if}
      {#if coat>0}<g opacity={coat}>{@render ring(r.i,coat)}</g>{/if}
    </g>
  {/each}
  {#if shake>0}{#each dust as d (d.i)}
    {@const f=(p*7+d.i*.32)%1}
    <circle cx={168+35*d.x+dx*(1-f)} cy={cy+24+f*12} r={1.3-.45*f} fill="#fff4d7" stroke="#a58d68" stroke-width=".45" opacity={shake*(1-f*.56)}/>
  {/each}{/if}
{/snippet}
{#snippet frying(drain:boolean)}
  {@const run=4*part(p,.03,drain?.65:.55)}
  {@const salt=part(p,.66,.89)}
  {@const zoom=drain?ease(p,.89,.98):0}
  <g transform="translate({zoom*(160-trayX)} {-4*zoom})">
    <g opacity={1-zoom}>{@render pan(oilX,oilY,s,1,drain?.72*(1-ease(run,3.8,4)):.76)}</g>
    {#if drain}
      <g transform="translate({trayX} {trayY+3}) scale(.67 1.03)">{@render plate()}</g>
      <g transform="translate({trayX} {trayY+3}) scale(.95 1.1)">{@render paper(.65*ease(run,.85,3.99))}</g>
    {:else}<g transform="translate({trayX} {trayY}) scale(-.56 .74)">{@render sieve()}</g>{/if}
    {#each groups as g (g)}
      {@const f=part(run-g)}
      {@const collect=ease(f,.08,.23)}
      {@const lift=ease(f,.23,.38)}
      {@const carry=ease(f,.32,.76)}
      {@const spread=ease(f,.75,.91)}
      {@const enter=ease(f,0,.08)-ease(f,.90,1)}
      {@const midx=oilX+(g%2?23:-23)}
      {@const midy=oilY+(g<2?-4:4)}
      {@const sourceX=trayX+(g%2?15:-15)}
      {@const sourceY=trayY+(g<2?-4:4)}
      {@const x=mix(drain?midx:sourceX,drain?sourceX:midx,carry)}
      {@const y=mix(drain?midy:sourceY,drain?sourceY:midy,carry)-25*lift*(1-carry)-25*Math.sin(Math.PI*carry)}
      {#if enter>0}<g transform="translate({x+12*(1-collect)+19*spread} {y+3-15*(1-collect)-19*spread}) rotate({-15+27*spread}) scale(.77)" opacity={enter}>{@render slotted()}</g>{/if}
      {#if drain && lift>0 && carry<.78}<g stroke="none" fill="#dbb052" opacity={1-carry}>
        {#each [-6,2,9] as d,i (d)}{@const drop=(lift+carry*2+i*.34)%1}<ellipse cx={x+d} cy={y+6+13*drop} rx="1.3" ry="2.4"/>{/each}
      </g>{/if}
      {#each rings.slice(g*8,g*8+8) as r (r.i)}
        {@const px=panSite(r.i)}
        {@const bx=traySite(r.i)}
        {@const from=drain?px:bx}
        {@const to=drain?bx:px}
        {@const dx=mix(from[0]-(drain?midx:sourceX),10*r.x,collect)}
        {@const dy=mix(from[1]-(drain?midy:sourceY),3.7*r.y,collect)}
        {@const rx=x+mix(dx,to[0]-(drain?sourceX:midx),spread)}
        {@const ry=y+mix(dy,to[1]-(drain?sourceY:midy),spread)}
        {@const gold=drain?1:ease(p,.35+.055*g,.79+.049*g)}
        <g transform="translate({rx} {ry}) rotate({r.angle*.41+11*Math.sin(carry*Math.PI)}) scale({.59-.05*gold} {.55-.06*gold})">{@render ring(r.i,1,.65*gold)}</g>
        {#if r.i%4===0}{@render fizz(rx,ry,.47,drain?.63*(1-lift):.79*spread)}{/if}
      {/each}
    {/each}
    {#if drain && p>.65}{@render sprinkle(salt,trayX,trayY-2,'#fff9e6',1.22)}{/if}
  </g>
  {#if !drain && run>=4}<g opacity={ease(p,.55,.60)}>{@render timer('≈1 min',part(p,.55,.94))}</g>{/if}
{/snippet}

{#if step===1}{@render sliceBulbs()}
{:else if step===2}{@render heating()}
{:else if step===3}{@render flouring()}
{:else if step===4 || step===5}{@render frying(step===5)}{/if}
