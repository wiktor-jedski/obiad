<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole } from './RatatouilleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cloves=[82,159,236], cols=[-25,-7,8,25], rows=[-32,-4,20];
  const cutOffsets=[-13,0,13], cutAngles=[-28,19,33,26,-32,12];
  const peppers=[79,159,239], sides=[-1,1], bands=[-1,-.5,0,.5,1];
  const seeds=[-25,-20,-16,-11,-6,0,6,12];
  const px=(u:number)=>-33+68*u;
  const mid=(u:number)=>4.6-.0065*(px(u)+3)**2;
  const py=(u:number,h:number)=>mid(u)+h*(12.5-9*u)*Math.sin(Math.PI*u)**.52;
  const curve=Array.from({length:35},(_,i)=>i/34);
  function line(h:number){return curve.map(u=>`${px(u).toFixed(2)} ${py(u,h).toFixed(2)}`);}
  function band(lo:number,hi:number){return `M${line(lo).join(' L')} L${line(hi).reverse().join(' L')}Z`;}
  const skin=band(-1,1), pieces=bands.slice(0,-1).map((lo,i)=>band(lo,bands[i+1]));
  const cutline=(h:number)=>'M'+line(h).join(' L');
  const seams=[cutline(-.5),cutline(0),cutline(.5)];
</script>

{#snippet knife(x:number,y:number,a:number,k:number)}
  <ChefKnife transform="translate({x} {y}) rotate({a}) scale({k}) translate(48 22)"/>
{/snippet}

{#snippet garlic()}
  {@const length=part(p,.035,.28)}
  {@const cross=6*part(p,.32,.96)}
  <defs>
    <g id="{id}-clove">{@render whole('garlic')}</g>
    <mask id="{id}-clove-outline" style="mask-type: alpha" maskUnits="userSpaceOnUse" x="-26" y="-33" width="52" height="55"><use href="#{id}-clove"/></mask>
    {#each rows.slice(0,-1) as y,r (y)}{#each cols.slice(0,-1) as x,c (x)}
      <clipPath id="{id}-cell-{r}-{c}"><rect {x} {y} width={cols[c+1]-x} height={rows[r+1]-y}/></clipPath>
    {/each}{/each}
  </defs>
  {#each cloves as x,i (x)}
    {@const at=.1+.68*(x+22-52)/210}
    {@const split=ease(length,at,at+.08)}
    {#each rows.slice(0,-1) as y,r (y)}{#each cols.slice(0,-1) as left,c (left)}
      {@const dy=(r===0?-3:3)*split}
      {@const touch=.09+.51*(124+rows[r+1]+dy-82)/71}
      {@const free=ease(cross,i*2+Math.min(c,1)+touch,i*2+Math.min(c,1)+touch+.11)}
      {@const right=cols[c+1]}
      {@const bottom=rows[r+1]}
      {@const dx=(cutOffsets[c]+(r===0?-2:2))*free}
      {@const scatter=((r===0?-7:7)+((c+i)%3-1)*3)*free}
      {@const angle=cutAngles[(i+r*3+c)%cutAngles.length]*free}
      <g transform="translate({x+dx} {124+dy+scatter}) rotate({angle} {(left+right)/2} {(y+bottom)/2})">
        {#if free>0}<g transform="translate(0 {3*free})" mask="url(#{id}-clove-outline)">
          <rect x={left} {y} width={right-left} height={bottom-y} fill="#bda377" stroke="none"/>
        </g>{/if}
        <use href="#{id}-clove" clip-path="url(#{id}-cell-{r}-{c})"/>
        <g mask="url(#{id}-clove-outline)" fill="none" stroke="#cfb88c" stroke-width="1.25">
          <path d="M{left} {rows[1]+(r===0?-.6:.6)}H{right}" opacity={split}/>
          <path d="M{left+.6} {y}V{bottom} M{right-.6} {y}V{bottom}" opacity={free}/>
        </g>
      </g>
    {/each}{/each}
  {/each}
  {#if p<.31}
    {@const travel=part(length,.10,.78)}
    <g opacity={1-ease(p,.28,.31)}>{@render knife(mix(52,262,travel),120-23*(1-ease(length,0,.1)+ease(length,.87,1)),-64,.55)}</g>
  {:else if p<.99}
    {@const k=Math.min(5,Math.floor(cross))}
    {@const f=cross-k}
    {@const cx=(n:number)=>cloves[Math.floor(n/2)]+cols[1+n%2]}
    <g opacity={ease(p,.31,.32)-ease(p,.96,.99)}>{@render knife(mix(cx(k),cx(Math.min(k+1,5)),ease(f,.77,1)),82+71*(part(f,.09,.60)-ease(f,.71,.89)),-104,.58)}</g>
  {/if}
{/snippet}

{#snippet chillies()}
  {@const halving=step===3}
  {@const cutting=halving?3*part(p,.02,.46):6*part(p,.025,.96)}
  {@const scraping=3*part(p,.48,.965)}
  <defs>
    <g id="{id}-skin"><path d={skin} fill="#c84032" stroke="#8c382a" stroke-width="1.5"/><path d="M-27 -3 Q-19 -5 -11 -1 T12 1" fill="none" stroke="#f18a60" stroke-width="2.3"/></g>
    {#each sides as sign,i (sign)}
      <clipPath id="{id}-half{i}"><path d={band(Math.min(0,sign),Math.max(0,sign))}/></clipPath>
      <g id="{id}-open{i}"><path d={band(Math.min(0,sign),Math.max(0,sign))} fill={sign===1?'#e77b4e':'#df6743'} stroke="#aa432c" stroke-width="1.2"/>
        <path d={seams[i*2]} fill="none" stroke="#f4ac71" stroke-width="1.25"/>
      </g>
    {/each}
    {#each pieces as path,i (path)}<clipPath id="{id}-ribbon{i}"><path d={path}/></clipPath>{/each}
  </defs>
  {#each peppers as x,i (x)}
    {@const open=halving?ease(cutting-i,.65,.82):1}
    {@const scrape=halving?part(scraping-i,.12,.69):1}
    {@const sweep=mix(21,-36,scrape)}
    <g transform="translate({x} 121)">
      {#each sides as sign,h (sign)}
        <g transform="translate(0 {sign*8.6*open})">
          {#if halving}
            {#if open<1}<use href="#{id}-skin" clip-path="url(#{id}-half{h})"/>{/if}
            {#if open>0}<use href="#{id}-open{h}" opacity={open}/>{/if}
          {:else}
            {@const parted=ease(cutting-h*3-i,.65,.82)}
            {#if parted===0}<use href="#{id}-open{h}"/>
            {:else}
              {#each [0,1] as half (half)}
                <g transform="translate(0 {(half===0?-3.2:3.2)*parted})">
                  <use href="#{id}-open{h}" clip-path="url(#{id}-ribbon{2*h+half})"/>
                  <path d={seams[h*2]} stroke="#b94a30" stroke-width=".9" fill="none" opacity={parted}/>
                </g>
              {/each}
            {/if}
          {/if}
        </g>
      {/each}
      {#if halving}
        {@const sweepOut=ease(scraping-i,.69,.80)}
        <g transform="translate({-2*sweepOut} {8.6*open+16*sweepOut}) rotate({-17*sweepOut} -33 -2)">
          <path d="M-33 -4 q-4 -.2 -6 -5 l-2 1 q0 6 6 9 l4 1 4 -5Z" fill="#668746" stroke="#4a633a" stroke-width="1.2"/>
        </g>
        {#if open>0}
          <path d="M-31 {8.6*open+mid(.03)+2} Q-18 {8.6*open+7} {Math.max(-31,sweep)} {8.6*open+py(Math.max(.03,(sweep+33)/68),.47)}" fill="none" stroke="#f6ca83" stroke-width="2.4" opacity={open*(1-ease(scrape,.85,1))}/>
          {#each seeds as seed,j (seed)}
            {@const contact=Math.min(seed,sweep)}
            {@const travel=(seed-contact)/(seed+36)}
            <ellipse cx={contact+travel*(j%3)*3.2} cy={8.6*open+mix(py((seed+33)/68,.42+(j%2)*.15),5+(j%3)*3.2,travel)+14*sweepOut} rx="2" ry="1.4" transform="rotate({(j%3-1)*15} {contact} {8.6*open+4})" fill="#fff0ad" stroke="#c4985f" stroke-width=".65" opacity={open}/>
          {/each}
        {/if}
      {/if}
    </g>
  {/each}
  {#if (halving && p<.475) || (!halving && p<.99)}
    {@const max=halving?2:5}
    {@const k=Math.min(max,Math.floor(cutting))}
    {@const f=cutting-k}
    {@const h=halving?0:k<3?-1:1}
    {@const t=part(f,.12,.65)}
    {@const next=Math.min(max,k+1)}
    {@const nextH=halving?0:next<3?-1:1}
    {@const reset=ease(f,.81,1)}
    <g opacity={1-ease(p,halving?.46:.96,halving?.475:.99)}>{@render knife(mix(peppers[k%3]+px(t),peppers[next%3]-33,reset),121+mix(h*8.6+py(t,h*.5),nextH*8.6+py(0,nextH*.5),reset)-17*(1-ease(f,0,.12)+ease(f,.72,1)),-64,.53)}</g>
  {:else if halving && p<.99}
    {@const k=Math.min(2,Math.floor(scraping))}
    {@const f=scraping-k}
    {@const t=part(f,.12,.69)}
    {@const x=mix(21,-36,t)}
    {@const reset=ease(f,.81,1)}
    <g opacity={ease(p,.475,.48)-ease(p,.965,.99)}>{@render knife(mix(peppers[k]+x,peppers[Math.min(2,k+1)]+21,reset),130+py(Math.max(.02,(x+33)/68),.42)+16*ease(f,.69,.8)-22*(1-ease(f,0,.12))-37*reset,-47,.54)}</g>
  {/if}
{/snippet}

{@render board()}
{#if step===1}{@render garlic()}{:else}{@render chillies()}{/if}
