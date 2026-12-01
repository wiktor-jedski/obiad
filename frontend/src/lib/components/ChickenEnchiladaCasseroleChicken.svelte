<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChickenBreast, { breastOutline } from './ChickenBreast.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { burner, fork, measuringCup } from './CarbonaraFood.svelte';
  import { pot, bubbles } from './AjiFood.svelte';
  import { cover, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { minutes } from './MejadraKitchen.svelte';

  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const red='#a73f2c';
  const centers=[89,219];
  const bounds=[94,132,170,215];
  const mids=[114,151,192];
  const midY=[121,121,133];
  const pieces=Array.from({length:6},(_,i)=>({i,b:Math.floor(i/3),j:i%3}));
  const cutOrder=[170,132,170,132].map((x,i)=>centers[Math.floor(i/2)]+(x-153)*.84);
  const land=[[-44,-4],[-14,-8],[20,-7],[-28,5],[11,4],[46,4]];
  const plateSites=[[-40,-9],[-2,-7],[34,-10],[-33,8],[3,9],[39,8]];
  const waterline='M101 89H220V110Q190 114 163 112T101 114Z';
  const forkOrder=[0,1,2,5,4,3];
  const seam=(k:number,x:number)=>79+k*8.6-.32*x+1.35*Math.sin(x*.19+k*.59);
  const bands=Array.from({length:12},(_,k)=>{
    const xs=[-29,-20,-12,-4,4,12,20,29];
    const top=xs.map(x=>`${x},${seam(k,x)-121}`);
    const bottom=xs.toReversed().map(x=>`${x},${seam(k+1,x)-121}`);
    return {k,poly:[...top,...bottom].join(' '),top:top.join(' ')};
  });
  const dx=(j:number)=>[-5,6,16][j];
  const dy=(j:number)=>[1,6,-3][j];
  const bx=(b:number,j:number)=>centers[b]+.84*(mids[j]-153)+dx(j);
  const by=(j:number)=>122+.84*(midY[j]-122)+dy(j);
</script>

<defs>
  <g id="{id}-raw"><ChickenBreast/></g>
  <g id="{id}-cooked"><ChickenBreast cooked/><path d={breastOutline} fill="#deac80" opacity=".24" stroke="none"/></g>
  <clipPath id="{id}-outline"><path d={breastOutline}/></clipPath>
  <clipPath id="{id}-above"><path d={waterline}/></clipPath>
  {#each [0,1,2] as j (j)}
    <clipPath id="{id}-slice{j}"><rect x={bounds[j]} y="86" width={bounds[j+1]-bounds[j]} height="70"/></clipPath>
  {/each}
  {#each bands as band (band.k)}<clipPath id="{id}-band{band.k}"><polygon points={band.poly}/></clipPath>{/each}
</defs>

<!-- One silhouette supplies both the original and the three sections right through poaching and shredding. -->
{#snippet piece(j:number,cooked:number)}
  <g transform="translate({-mids[j]} {-midY[j]})" clip-path="url(#{id}-slice{j})">
    {#if cooked<1}<use href="#{id}-raw"/>{/if}
    {#if cooked>0}<use href="#{id}-cooked" opacity={cooked}/>{/if}
    <g clip-path="url(#{id}-outline)">
      {#each [bounds[j],bounds[j+1]] as edge (edge)}
        <path d="M{edge} 86v68" stroke={cooked>.5?'#b47f59':'#bb817a'} stroke-width="3.5"/>
      {/each}
    </g>
  </g>
{/snippet}

{#snippet cut()}
  {@const clock=4*part(p,.025,.94)}
  {@const i=Math.min(3,Math.floor(clock))}
  {@const f=clock-i}
  {@const next=ease(f,.77,1)}
  {@render board()}
  {#each centers as cx,b (cx)}
    {@const first=ease(clock,2*b+.5,2*b+.8)}
    {@const last=ease(clock,2*b+1.5,2*b+1.8)}
    {#if clock<2*b+1.5}
      <g transform="translate({cx} 122) scale(.84) translate(-153 -122)">
        <clipPath id="{id}-rest{b}"><rect x="93" y="86" width={clock<2*b+.5?123:77} height="71"/></clipPath>
        <g clip-path="url(#{id}-rest{b})"><use href="#{id}-raw"/></g>
      </g>
    {/if}
    {#each [0,1,2] as j (j)}
      {@const released=j===2?first:last}
      {#if clock>=2*b+(j===2?.5:1.5)}
        <g transform="translate({cx+.84*(mids[j]-153)+dx(j)*released} {122+.84*(midY[j]-122)+dy(j)*released}) scale(.84)">{@render piece(j,0)}</g>
      {/if}
    {/each}
  {/each}
  <ChefKnife transform="translate({mix(cutOrder[i],cutOrder[Math.min(3,i+1)],next)+6.6} {66+42*(ease(f,.12,.50)-ease(f,.54,.79))}) rotate(-105) scale(.78)"/>
{/snippet}

{#snippet sauce(level:number)}
  {#if level>0}
    <ellipse cx="160" cy="116" rx={81*Math.sqrt(level)} ry={16.6*level} fill={red} fill-opacity=".89" stroke="none"/>
    <path d="M100 121q14 6 35 6 m43-22q16-1 27 3 m-13 17q11-1 17-4" stroke="#e18153" fill="none" stroke-width="1.7" opacity={level}/>
  {/if}
{/snippet}

{#snippet coveredChicken(level:number,cook:number,stir=0,phase=0)}
  {@render sauce(level)}
  {#if level>0}
    <g clip-path="url(#{id}-above)" opacity={level}>
      {#each pieces.slice(0,3) as q (q.i)}
        <g transform="translate({160+land[q.i][0]+stir*Math.sin(phase)*5} {116+land[q.i][1]+stir*(1-Math.cos(phase))*2}) rotate({(q.i%3-1)*11}) scale(.64 .34)">{@render piece(q.j,cook)}</g>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet fillPot()}
  {@const frame=ease(p,.02,.25)}
  {@const leave=ease(p,.56,.67)}
  {@const angle=23*frame}
  {@const rad=angle*Math.PI/180}
  {@const scale=mix(1,.60,frame)}
  {@const x0=mix(160,93,frame)-102*leave}
  {@const y0=mix(122,50,frame)-51*leave}
  {@const level=ease(p,.735,.94)}
  <g transform="translate({288*(1-frame)} 0)">{@render pot('#857a70',false)}</g>
  {#if leave<1}<g transform="translate({x0} {y0}) rotate({angle}) scale({scale}) translate(-160 -122)">{@render board()}</g>{/if}
  {#each pieces as q (q.i)}
    {@const order=5-q.i}
    {@const slide=ease(p,.235+order*.035,.35+order*.035)}
    {@const fall=ease(p,.35+order*.035,.425+order*.035)}
    {@const xx=mix(bx(q.b,q.j),276,slide)-160}
    {@const yy=mix(by(q.j),148,slide)-122}
    {@const x=mix(x0+scale*(xx*Math.cos(rad)-yy*Math.sin(rad)),160+land[q.i][0],fall)}
    {@const y=mix(y0+scale*(xx*Math.sin(rad)+yy*Math.cos(rad)),116+land[q.i][1],fall)}
    <g transform="translate({x} {y}) rotate({angle*(1-fall)+(q.i%3-1)*11*fall}) scale({mix(.84*scale,.64,fall)} {mix(.84*scale,.34,fall)})">{@render piece(q.j,0)}</g>
  {/each}
  {@render coveredChicken(level,0)}
  {#if p>.58 && p<.995}
    {@const arrive=ease(p,.58,.68)}
    {@const exit=ease(p,.93,.995)}
    {@const tip=ease(p,.66,.735)-ease(p,.925,.985)}
    {@const lipX=177+58*(1-arrive)+38*exit}
    {@const lipY=64-15*(1-arrive)-13*exit}
    {@const head=ease(p,.70,.735)}
    {@const tail=ease(p,.91,.945)}
    {#if head>tail}<path d="M{lipX} {lipY}Q{lipX-4} 81 173 116" fill="none" stroke={red} stroke-width="6.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
    <g transform="translate({lipX} {lipY}) rotate({-61*tip}) scale(.83) translate(27 25)" opacity={arrive*(1-exit)}>{@render measuringCup(1-level,red)}</g>
  {/if}
{/snippet}

{#snippet simmer()}
  {@const lifted=1-ease(p,.015,.15)+ease(p,.28,.37)-ease(p,.53,.61)+ease(p,.72,.81)}
  {@const cook=ease(p,.13,.76)}
  {@const stir=ease(p,.345,.39)-ease(p,.50,.55)}
  {@const phase=part(p,.37,.53)*2*Math.PI}
  {@render burner(160,181,.46*ease(p,0,.12))}{@render pot('#857a70',false)}
  {#each pieces as q (q.i)}
    <g transform="translate({160+land[q.i][0]+stir*Math.sin(phase)*5} {116+land[q.i][1]+stir*(1-Math.cos(phase))*2}) rotate({(q.i%3-1)*11}) scale(.64 .34)">{@render piece(q.j,cook)}</g>
  {/each}
  {@render coveredChicken(1,cook,stir,phase)}
  {@render bubbles(p,cook*.78)}
  {#if stir>0}<g opacity={stir}><WoodenSpoon x={158+43*Math.sin(phase)} y={117+8*Math.cos(phase)-25*(1-stir)} angle={20+16*Math.sin(phase)}/></g>{/if}
  <g transform="translate(160 116) scale(.91 .68) translate(-146 -120)">{@render cover(Math.min(1,lifted),cook)}</g>
  {#if cook>0}<g opacity={cook*.7}>{@render steam(141,96-(1-lifted)*23,p)}</g>{/if}
  <g opacity={ease(p,.12,.2)}>{@render minutes(20,65,57)}</g>
  <g transform="translate(146 108) scale(.89) translate(-171 -134)">{@render thermometer(.67+.33*part(p,.805,.96),'74°C')}</g>
{/snippet}

{#snippet shred()}
  {@const frame=ease(p,.01,.16)}
  {@const px=mix(160,73,frame)}
  {@const py=mix(116,102,frame)}
  {@const size=mix(1,.55,frame)}
  {@const plateX=mix(433,216,frame)}
  {@const pull=6*part(p,.50,.97)}
  {@const group=Math.min(5,Math.floor(pull))}
  {@const f=pull-group}
  {@const grip=ease(f,.02,.22)-ease(f,.72,.90)}
  {@const out=ease(f,.23,.69)*(1-ease(f,.77,1))}
  <g transform="translate({px} {py}) scale({size}) translate(-160 -116)">{@render pot(red,false)}{@render sauce(1)}</g>
  <g transform="translate({plateX} 132) scale(1.05 1.33)">{@render plate()}</g>
  {#each [0,1] as b (b)}
    {@const t=part(p,.165+.18*b,.345+.18*b)}
    {@const fly=ease(t,.20,.75)}
    {@const exit=ease(t,.77,.99)}
    {@const collect=ease(t,.08,.23)}
    {@const unload=ease(t,.68,.83)}
    {@const sx=mix(px+(b?9:-13)*size,plateX,fly)}
    {@const sy=mix(py+(b?5:-5)*size,132+(b?9:-9),fly)-36*Math.sin(Math.PI*fly)}
    {#if t>0 && t<1}<g transform="translate({sx+10*exit+12*(1-ease(t,0,.18))} {sy+4-20*exit}) scale(1.34 .81)" opacity={ease(t,0,.12)*(1-exit)}>{@render slotted()}</g>{/if}
    <mask id="{id}-lifting{b}" maskUnits="userSpaceOnUse" x="0" y="0" width="320" height="200">
      <rect width="320" height="200" fill="white" opacity={.11+.89*ease(t,.18,.44)}/>
      {#if b===0}<path d={waterline} transform="translate({px} {py}) scale({size}) translate(-160 -116)" fill="white"/>{/if}
    </mask>
    <g mask="url(#{id}-lifting{b})">
    {#each pieces.slice(b*3,b*3+3) as q (q.i)}
      {@const packed=(q.j-1)*15}
      {@const x=sx+mix(mix((land[q.i][0]-(b?9:-13))*size,packed,collect),plateSites[q.i][0],unload)}
      {@const y=mix(py+land[q.i][1]*size,132+plateSites[q.i][1],fly)-36*Math.sin(Math.PI*fly)}
      {@const turn=b?5-q.j:q.j}
      {@const tear=ease(pull,turn+.22,turn+.69)}
      <g transform="translate({x} {y}) rotate({(q.i%3-1)*11*(1-fly)}) scale({mix(.64*size,.68,fly)} {mix(.34*size,.42,fly)})">
        {#if tear===0}{@render piece(q.j,1)}
        {:else}
          {#each bands as band (band.k)}
            {@const direction=band.k%2?1:-1}
            <g transform="translate({direction*(9+band.k%3*3)*tear} {(band.k-5)*2.1*tear}) rotate({direction*4*tear})">
              <g clip-path="url(#{id}-band{band.k})">{@render piece(q.j,1)}
                <g transform="translate({-mids[q.j]} {-midY[q.j]})" clip-path="url(#{id}-slice{q.j})"><g clip-path="url(#{id}-outline)"><polyline transform="translate({mids[q.j]} {midY[q.j]+1.3})" points={band.top} stroke="#f9debb" fill="none" stroke-width="2.3"/></g></g>
              </g>
            </g>
          {/each}
        {/if}
      </g>
    {/each}
    </g>
  {/each}
  {#if p>.48 && p<.995}
    {@const here=plateSites[forkOrder[group]]}
    {@const next=plateSites[forkOrder[Math.min(5,group+1)]]}
    {@const reposition=ease(f,.76,1)}
    {@const x=plateX+mix(here[0],next[0],reposition)}
    {@const y=132+mix(here[1],next[1],reposition)}
    {@const approach=ease(p,.48,.51)-ease(p,.965,.995)}
    {#each [-1,1] as side (side)}<g transform="translate({x+side*(4+10*out)} {y+side*2-13*(1-grip)-14*(1-approach)}) scale({side*.69} .76)" opacity={approach}>{@render fork()}</g>{/each}
  {/if}
{/snippet}

{#if step===1}{@render cut()}{:else if step===2}{@render fillPot()}{:else if step===3}{@render simmer()}{:else if step===4}{@render shred()}{/if}
