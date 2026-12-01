<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { cabbageFace, apple, log, ribbon } from './RosemaryBraisedRedCabbageWithKabanosFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const id=$props.id();
  const sides=[-1,1];
  const bands=[0,1,2,3,4,5,6,7];
  const lanes=[0,1,2];
  const rowEdges=[-47,-10,13,44];
  const kRows=Array.from({length:8},(_,i)=>88+9.55*i);
  const kEdges=[94,134,174,214];
  const chilliEdges=Array.from({length:13},(_,i)=>-42+i*7.5);
  const chilliAxis='M-42 -6Q-18 -1 4 4Q26 8 48 -6';
  const chilliMiddle=(x:number)=>x<4?-6+10*(x+42)/46:4+.10*(x-4)-.0074*(x-4)**2;
  const chilliContact=(n:number,side:number)=>n+.1+.53*(122+1.6*(chilliMiddle(chilliEdges[n+1])+side*6+5)-82)/76;
  function leafStroke(i:number) {
    const side=i<7?-1:1, x=9*(7-i%7);
    const span=42*Math.sqrt(1-(x/73)**2);
    return {x:160+side*(14+x),top:116-span,bottom:118+span};
  }
</script>

{#snippet blade(x:number,y:number,a=-106,k=.62)}
  <ChefKnife transform="translate({x} {y}) rotate({a}) scale({k}) translate(48 22)"/>
{/snippet}

{#snippet cabbage()}
  {@const split=ease(p,.117,.19)}
  {@const cores=2*part(p,.19,.44)}
  {@const cuts=14*part(p,.46,.96)}
  {@render board()}
  <defs>
    <g id="{id}-head">{@render cabbageFace()}</g>
    <clipPath id="{id}-leaf"><path d="M0 -52H77V50H20L0 -3Z"/></clipPath>
    <clipPath id="{id}-core"><path d="M0 -3L20 50H0Z"/></clipPath>
    {#each bands as j (j)}<clipPath id="{id}-band{j}"><rect x={9*j} y="-50" width="9" height="100"/></clipPath>{/each}
  </defs>
  {#each sides as side,h (side)}
    {@const remove=ease(cores-h,.60,1)}
    <g transform="translate({160+side*14*split} 116) scale({side} 1)">
      {#each bands as j (j)}
        {@const at=h*7+Math.min(7-j,6)+.60}
        {@const freed=ease(cuts,at,at+.33)}
        {@const mid=9*j+4.5}
        {@const height=30*Math.sqrt(1-(mid/74)**2)}
        <g transform="translate({(2+j*4.05)*freed} {3*freed})">
          {#if freed<1}<g opacity={1-freed} clip-path="url(#{id}-band{j})"><g clip-path="url(#{id}-leaf)"><use href="#{id}-head" transform="scale({side} 1)"/></g></g>{/if}
          {#if freed>0}<g transform="translate({mid} {-3+((j*5+h)%7-3)*2})" opacity={freed}>
            {#each sides as strand (strand)}
              <g transform="translate({strand*2.7} {strand*(3+j%3)}) rotate({-77+((j*7+h*3)%23)-11+strand*8}) scale({height/(j===0?24:18)} .84)">
                {@render ribbon(j+h+Number(strand>0),0)}
              </g>
            {/each}
          </g>{/if}
        </g>
      {/each}
      {#if remove<1}<g transform="translate({-5.5*remove} {37*remove})" opacity={1-ease(remove,.72,1)}><g clip-path="url(#{id}-core)"><use href="#{id}-head" transform="scale({side} 1)"/></g></g>{/if}
    </g>
  {/each}
  {#if p<.18}
    <g opacity={1-ease(p,.13,.18)}>{@render blade(160,63+97*part(p,.028,.117)-30*ease(p,.12,.17),-106,.47)}</g>
  {:else if p<.46}
    {@const h=Math.min(1,Math.floor(cores))}
    {@const f=cores-h}
    {@const side=sides[h]}
    {@const score=part(f,.10,.6)}
    <g opacity={ease(p,.18,.20)*(1-ease(f,.69,1))}>{@render blade(160+side*(14+17*score),113+45*score-25*(1-ease(f,0,.1)+ease(f,.69,1)),side<0?-86:-126,.63)}</g>
  {:else if p<.99}
    {@const n=Math.min(13,Math.floor(cuts))}
    {@const f=cuts-n}
    {@const here=leafStroke(n)}
    {@const next=leafStroke(Math.min(n+1,13))}
    {@const move=ease(f,.76,1)}
    <g opacity={ease(p,.46,.475)-ease(p,.96,.99)}>{@render blade(mix(here.x,next.x,move),mix(here.top-16+(here.bottom-here.top+16)*part(f,.08,.60),next.top-16,ease(f,.66,1)),-106,.44)}</g>
  {/if}
{/snippet}

{#snippet redChilli()}
  {@const trim=ease(p,.06,.12)}
  {@const score=part(p,.17,.33)}
  {@const split=ease(p,.33,.41)}
  {@const cuts=11*part(p,.42,.965)}
  {@render board()}
  <defs>
    <g id="{id}-pod">{@render chilli(false)}</g>
    {#each sides as side (side)}
      <clipPath id="{id}-strip{side}"><path d="{chilliAxis}V{side*28}H-42Z"/></clipPath>
    {/each}
    <clipPath id="{id}-stem"><rect x="-65" y="-25" width="23" height="48"/></clipPath>
    <mask id="{id}-skin" maskUnits="userSpaceOnUse" x="-54" y="-22" width="105" height="48" style="mask-type:alpha"><use href="#{id}-pod"/></mask>
    {#each sides as side (side)}
      <g id="{id}-half{side}" clip-path="url(#{id}-strip{side})">
        <use href="#{id}-pod"/>
        {#if score>0}<path d={chilliAxis} mask="url(#{id}-skin)" pathLength="1" stroke-dasharray="{score} 2" stroke="#f8af70" stroke-width="2.4" fill="none" opacity={score}/>{/if}
      </g>
    {/each}
  </defs>
  <g transform="translate(166 122) scale(1.6)">
    {#if trim<1}<g transform="translate({-12*trim} {-11*trim}) rotate({-16*trim} -44 -7)" opacity={1-ease(trim,.65,1)}>
      <use href="#{id}-pod" clip-path="url(#{id}-stem)"/>
    </g>{/if}
    {#each sides as side,row (side)}
      {@const n=Math.min(10,Math.floor(cuts))}
      {@const first=cuts<=chilliContact(n,side)?n:n===10?12:n+1}
      {#if first<12}
        <clipPath id="{id}-uncut{row}"><rect x={chilliEdges[first]} y="-26" width={48-chilliEdges[first]} height="54"/></clipPath>
        <g transform="translate(0 {side*6*split})" clip-path="url(#{id}-uncut{row})"><use href="#{id}-half{side}"/></g>
      {/if}
      {#each chilliEdges.slice(1,first+1) as right,c (right)}
        {@const left=chilliEdges[c]}
        {@const mid=(left+right)/2}
        {@const at=chilliContact(Math.min(c,10),side)}
        {@const free=ease(cuts,at,at+.24)}
        {@const scatter=(c*7+row*2)%5-2}
        <clipPath id="{id}-pep{row}-{c}"><rect x={left} y="-26" width={right-left} height="54"/></clipPath>
        <g transform="translate({(c-10)*2.5*free} {side*6*split+scatter*2*free}) rotate({scatter*13*free} {mid} {chilliMiddle(mid)})">
          <g clip-path="url(#{id}-pep{row}-{c})">
            <use href="#{id}-half{side}"/>
            <g clip-path="url(#{id}-strip{side})"><path d="M{right-.5} -21v46" mask="url(#{id}-skin)" fill="none" stroke="#efa76c" stroke-width="1.8" opacity={free}/></g>
          </g>
        </g>
      {/each}
    {/each}
  </g>
  {#if p<.145}
    <g opacity={1-ease(p,.115,.145)}>{@render blade(166-42*1.6,81+47*(part(p,.02,.067)-ease(p,.087,.138)),-104,.53)}</g>
  {:else if p<.408}
    {@const x=mix(-42,48,score)}
    <g opacity={ease(p,.145,.16)-ease(p,.37,.408)}>{@render blade(166+1.6*x,122+1.6*chilliMiddle(x)-24*(1-ease(p,.147,.17)+split),-146,.58)}</g>
  {:else if p<.99}
    {@const n=Math.min(10,Math.floor(cuts))}
    {@const f=cuts-n}
    <g opacity={ease(p,.408,.42)-ease(p,.965,.99)}>{@render blade(166+1.6*mix(chilliEdges[n+1],chilliEdges[Math.min(11,n+2)],ease(f,.78,1)),82+76*(part(f,.1,.63)-ease(f,.68,.86)),-104,.58)}</g>
  {/if}
{/snippet}

{#snippet bramley()}
  {@const trim=2*part(p,.025,.32)}
  {@const flip=ease(p,.315,.43)}
  {@const cross=2*part(p,.44,.69)}
  {@const down=2*part(p,.70,.96)}
  {@render board()}
  <defs>
    <g id="{id}-apple">{@render apple(flip)}</g>
    <clipPath id="{id}-middle"><rect x="-9" y="-48" width="18" height="94"/></clipPath>
    {#each sides as side (side)}<mask id="{id}-flesh{side}" maskUnits="userSpaceOnUse" x="0" y="-48" width="48" height="94" style="mask-type:alpha"><use href="#{id}-apple" transform="scale({side} 1)"/></mask>{/each}
  </defs>
  {#each sides as side,h (side)}
    {@const gap=9*ease(trim-h,.61,.97)+19*flip}
    <g transform="translate({160+side*gap} 118) scale({side} 1)">
      {#each lanes as r (r)}
        {#each [0,1] as c (c)}
          {@const l=c===0?9:27}
          {@const right=c===0?27:46}
          {@const x=160+side*(28+(side===-1?l:right))}
          {@const passed=.07+.61*(x-76)/168}
          {@const rowShift=r===0?-5*ease(cross,passed,passed+.17):r===2?6*ease(cross,1+passed,1.17+passed):0}
          {@const hit=.08+.51*(rowEdges[r+1]+rowShift+57)/114}
          {@const loose=ease(down,h+hit,h+hit+.23)}
          {@const colShift=((c===0?-6:6)+(r-1)*3*side)*loose}
          {@const tilt=(((r*7+c*11+h*5)%27)-13)*loose}
          <clipPath id="{id}-fruit{h}{r}{c}"><rect x={l} y={rowEdges[r]} width={right-l} height={rowEdges[r+1]-rowEdges[r]}/></clipPath>
          <g transform="translate({colShift} {rowShift}) rotate({tilt} {(l+right)/2} {(rowEdges[r]+rowEdges[r+1])/2})">
            {#if loose>0}<g transform="translate({side*2*loose} {3.5*loose})" opacity={loose}><rect x={l} y={rowEdges[r]} width={right-l} height={rowEdges[r+1]-rowEdges[r]} fill="#c59c5d" stroke="none" mask="url(#{id}-flesh{side})"/></g>{/if}
            <g clip-path="url(#{id}-fruit{h}{r}{c})">
              <use href="#{id}-apple" transform="scale({side} 1)"/>
              <g mask="url(#{id}-flesh{side})" fill="none" stroke="#b89961" stroke-width="2">
                {#if c===0}<path d="M9 -44v89" opacity={ease(trim-h,.61,.89)}/>{/if}
                <path d="M27 -44v89" opacity={loose}/>
                <path d="M8 -10h39" opacity={ease(cross,passed,passed+.17)}/>
                <path d="M8 13h39" opacity={ease(cross,1+passed,1.17+passed)}/>
              </g>
            </g>
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if flip<1}<g transform="translate({160+48*flip} {118-67*flip}) rotate({28*flip})" opacity={1-ease(flip,.75,1)}>
    <g clip-path="url(#{id}-middle)"><use href="#{id}-apple"/></g>
    <g opacity={ease(trim,1.6,1.94)}><path d="M-7 -26Q-1 -22 7 -26V28Q2 33 -7 28Z" fill="#eddfae" stroke="#c2b58b" stroke-width="1.2"/><path d="M-4 -1q-2 -7 1 -11q5 7 -1 11 m6 10q5 -7 3 -12q-6 7 -3 12" fill="#82543b" stroke="none"/></g>
  </g>{/if}
  {#if p<.34}
    {@const h=Math.min(1,Math.floor(trim))}
    {@const f=trim-h}
    <g opacity={1-ease(p,.32,.34)}>{@render blade(mix(160+sides[h]*9,169,ease(f,.82,1)),63+97*(part(f,.08,.61)-ease(f,.66,.85)),-106,.47)}</g>
  {:else if p>=.425 && p<.70}
    {@const n=Math.min(1,Math.floor(cross))}
    {@const f=cross-n}
    <g opacity={ease(p,.425,.44)-ease(p,.69,.70)}>{@render blade(76+168*(part(f,.07,.68)-ease(f,.79,1)),118+rowEdges[n+1]+(n===0?23*ease(f,.80,1):0)-22*(1-ease(f,0,.07)+Math.sin(Math.PI*ease(f,.69,1))),-165,.56)}</g>
  {:else if p>=.70 && p<.995}
    {@const h=Math.min(1,Math.floor(down))}
    {@const f=down-h}
    <g opacity={ease(p,.70,.715)-ease(p,.96,.995)}>{@render blade(mix(160+sides[h]*55,215,ease(f,.79,1)),61+114*(part(f,.08,.59)-ease(f,.68,.85)),-106,.46)}</g>
  {/if}
{/snippet}

{#snippet kabanos()}
  {@const cut=2*part(p,.025,.52)}
  {@const stage=ease(p,.54,.73)}
  {@const tip=ease(p,.73,.85)}
  {@const away=ease(p,.91,.995)}
  {@const zoom=mix(1,.64,stage)}
  {@const lipX=mix(285,161,stage)-202*away}
  {@const lipY=mix(129,72,stage)-55*away}
  {@const angle=27*tip}
  <g transform="translate({160+308*(1-stage)} 140) scale(1.75 1.77)">{@render plate()}</g>
  <g transform="translate({lipX} {lipY}) rotate({angle}) scale({zoom}) translate(-285 -129)">{@render board()}</g>
  <defs>
    <g id="{id}-sausage"><path d="M94 -.8Q91 -4.5 98 -4.5C114 -4.2 127 -2.6 144 -3.2S184 -4.8 208 -4.2Q214 -4.4 214 -.6Q214 3 210 3.1Q182 2.5 154 4Q134 5.2 115 3.8L98 3.1Q93 3.2 94 -.8Z" fill="#a35238" stroke="#77422e" stroke-width="1.25"/><path d="M98 -2.6Q114 -2 125 -1.6m6 .1 5 .3m7 -.4 11 -.5m9 -.7 12 -.1m5 -.2 4 .1m7 -.1 12 -.6" fill="none" stroke="#d38b66" stroke-width="1.25"/><path d="m94 -.5 -2 1m122 -1 2 -1" stroke="#794331" stroke-width="1.2"/></g>
    {#each lanes as c (c)}<clipPath id="{id}-link{c}"><rect x={c===0?91:kEdges[c]} y="-6" width={c===1?40:43} height="12"/></clipPath>{/each}
  </defs>
  {#each kRows as y,r (y)}
    {@const hit=.09+.53*(y+4-72)/95}
    {#each lanes as c (c)}
      {@const space=c===0?-12*ease(cut,hit,hit+.20):c===2?12*ease(cut,1+hit,1.20+hit):0}
      {@const mid=kEdges[c]+20}
      {@const at=.743+.029*(2-c)+.003*r}
      {@const slide=ease(p,at,at+.042)}
      {@const drop=part(p,at+.042,at+.086)}
      {@const a=angle*Math.PI/180}
      {@const bx=zoom*(mid+space-285)*(1-slide)}
      {@const by=zoom*(y-129)*(1-slide)}
      {@const dx=mix(lipX+bx*Math.cos(a)-by*Math.sin(a),112+45*c+2.6*(r-3.5)+3*((r+c)%3-1),drop)}
      {@const dy=mix(lipY+bx*Math.sin(a)+by*Math.cos(a),118+6.2*r+2.1*(c%2),drop*drop)}
      <g transform="translate({dx} {dy}) rotate({angle*(1-drop)+(4*((r+c)%3)-4)*drop}) scale({mix(zoom,.82,drop)})">
        <g opacity={1-drop} transform="translate({-mid} 0)"><g clip-path="url(#{id}-link{c})"><use href="#{id}-sausage"/></g>
          {#if c>0}<ellipse cx={kEdges[c]+.55} rx="1.65" ry="3.15" fill="#dc9a7e" stroke="#934d39" stroke-width="1" opacity={ease(cut,c-1+hit,c-1+hit+.18)}/>{/if}
        </g>
        {#if drop>0}<g opacity={drop}>{@render log(r+c,0)}</g>{/if}
      </g>
    {/each}
  {/each}
  {#if p<.56}
    {@const n=Math.min(1,Math.floor(cut))}
    {@const f=cut-n}
    <g opacity={1-ease(p,.515,.56)}>{@render blade(134+40*n+(n===0?40*ease(f,.81,1):0),72+95*(part(f,.09,.62)-ease(f,.70,.88)),-106,.54)}</g>
  {/if}
{/snippet}

{#if step===1}{@render cabbage()}{:else if step===3}{@render redChilli()}{:else if step===4}{@render bramley()}{:else if step===5}{@render kabanos()}{/if}
