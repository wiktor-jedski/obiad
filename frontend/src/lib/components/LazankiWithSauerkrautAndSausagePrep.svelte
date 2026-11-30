<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import CarbonaraCut from './CarbonaraCut.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { towel } from './RatatouilleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cabbageColumns=Array.from({length:13},(_,i)=>i);
  const cabbageRows=Array.from({length:8},(_,i)=>i);
  // Long individual brined shreds: every small piece retains its own original edge.
  const ribbons=cabbageRows.map((r)=>{
    const y=95+r*7.9;
    return 'M88 '+y+' '+Array.from({length:13},(_,i)=>`q5.3 ${Math.sin(i*1.7+r)*4.5} 11.1 ${Math.sin(i*1.3+r)*2.1}`).join(' ');
  });
  const mushroomEdges=[-40,-27,-16,-7,0];
  const capTops=[-24,-31,-34,-35];
  const sausageEdges=[-51,-35,-17,1,18,35,52];
</script>

{#snippet chopKraut()}
  {@const t=part(p,.035,.94)*12}
  {@const pass=Math.min(11,Math.floor(t))}
  {@const f=t-pass}
  {@const done=pass+Number(f>=.52)}
  {@const down=ease(f,.045,.52)-ease(f,.59,.84)}
  {@render board()}
  <defs>
    {#each ribbons as d,r (r)}<g id="{id}-r{r}" fill="none"><path {d} stroke="#8e7854" stroke-width="5.1" /><path {d} stroke={['#fff0c2','#f4e3a8','#efe8b5'][r%3]} stroke-width="3.4" /></g>{/each}
    <g id="{id}-bundle">{#each cabbageRows as r (r)}<use href="#{id}-r{r}" />{/each}</g>
  </defs>
  {#if done<12}
    <clipPath id="{id}-uncut"><rect x={done?88+done*11.1:84} y="82" width="155" height="84" /></clipPath>
    <use href="#{id}-bundle" clip-path="url(#{id}-uncut)" />
  {/if}
  {#each cabbageColumns as c (c)}
    {#if c<done || done===12}
      {@const split=ease(t-Math.min(c,11),.52,.92)}
      {@const edge=c?88+c*11.1:84}
      <clipPath id="{id}-cut{c}"><rect x={edge} y="82" width={c===0 || c===12?15.1:11.1} height="84" /></clipPath>
      {#each cabbageRows as r (r)}
        <g transform="translate({((c-8)*4.4-.7*(r%2))*split} {(r-3.5)*.8*split}) rotate({(r%2?6:-6)*split} {edge+6} {95+r*7.9})"><use href="#{id}-r{r}" clip-path="url(#{id}-cut{c})" /></g>
      {/each}
    {/if}
  {/each}
  <g opacity={1-ease(p,.94,.995)}><ChefKnife transform="translate({88+(pass+1+Number(pass<11)*ease(f,.84,1))*11.1} {80+75*down}) rotate({-42-63*down}) scale(.79) translate(48 22)" /></g>
{/snippet}
{#snippet button()}
  <path d="M-10 -4 Q-9 5 -14 18 Q-16 24 -4 25 Q8 27 14 22 Q9 8 11 -5Z" fill="#f2e6d3" stroke="#a99179" />
  <path d="M-6 7 l-2 12 M2 11 l1 9" fill="none" stroke="#c6b6a2" stroke-width="1.6" />
  <path d="M-37 -6 Q-37 -20 -24 -28 Q-7 -40 13 -33 Q31 -28 37 -9 Q41 -6 33 -2 Q4 9 -29 2 Q-34 0 -37 -6Z" fill="#d5b999" stroke="#8e715a" />
  <path d="M-37 -6 Q-21 -1 -4 -4 Q17 -6 36 -9 Q39 -4 27 0 Q1 8 -27 3Z" fill="#a98973" stroke="#836853" stroke-width="1.1" />
  <path d="M-29 -14 Q-21 -26 -7 -28" fill="none" stroke="#f4dfc5" stroke-width="3" />
{/snippet}
{#snippet sliceFace(k:number)}
  {@const top=capTops[k]}
  {#if k>=2}<path d="M-9 -4 Q-9 5 -12 17 Q-13 22 -6 22 Q1 22 1 19 L-1 -4Z" fill="#f3e7d4" stroke="#a38769" stroke-width="1.3" />{/if}
  <path d="M-20 -3 Q-19 {top+2} -7 {top} Q3 {top} 4 -4 Q0 3 -8 3 Q-15 3 -20 -3Z" fill="#f0ddba" stroke="#9e7b5d" stroke-width="1.5" />
  <path d="M-19 -3 Q-11 -7 -1 -5 L3 -4 Q0 1 -8 1 Q-15 1 -19 -3Z" fill="#b08b73" stroke="none" />
  <path d="m-16 -3 2 2 m2 -3 2 3 m2 -3 2 2" fill="none" stroke="#896a56" stroke-width="1" />
{/snippet}
{#snippet mushrooms()}
  {@const wiped=ease(p,.04,.20)}
  {@const t=part(p,.25,.96)*7}
  {@const n=Math.min(6,Math.floor(t))}
  {@const f=t-n}
  {@const done=n+Number(f>=.52)}
  {@const turn=ease(t,.53,1.08)}
  {@const down=ease(f,.05,.52)-ease(f,.59,.86)}
  {@const blade=(k:number)=>k===0?160:(k<=3?142:178)+(k<=3?1:-1)*mushroomEdges[1+(k-1)%3]}
  {@const baseY=(k:number)=>k===0?146:k<=3?140:152}
  {@render board()}
  <defs><g id="{id}-button">{@render button()}
    <g fill="#836845" stroke="none" opacity={1-wiped}><path d="m-21 -21 3 -2 2 2 -1 1.6Z m25 -7 2 -1 1 1.7 -2 1Z m15 11 3 1 -1 2 -2 -.4Z" /><circle cx="-10" cy="-16" r="1.5" /></g>
  </g></defs>
  {#each [0,1] as h (h)}
    {@const count=Math.min(3,Math.max(0,done-1-h*3))}
    {@const start=1+h*3}
    <defs><clipPath id="{id}-half{h}"><rect x="-42" y="-42" width="42" height="73" /></clipPath>
      <g id="{id}-turned{h}" clip-path="url(#{id}-half{h})"><use href="#{id}-button" transform="scale({h?-1:1} 1)" /></g>
    </defs>
    <g transform="translate({mix(160,h?178:142,turn)} {mix(120,h?126:114,turn)}) scale({h?-1:1} 1)">
      {#if count<3}
        <clipPath id="{id}-rest{h}"><rect x={count?mushroomEdges[count]:-42} y="-45" width="91" height="90" /></clipPath>
        <use href="#{id}-turned{h}" clip-path="url(#{id}-rest{h})" />
      {/if}
      {#each mushroomEdges.slice(1) as end,k (end)}
        {#if k<count || count===3}
          {@const split=ease(t-start-Math.min(k,2),.52,.93)}
          <clipPath id="{id}-sl{h}-{k}"><rect x={mushroomEdges[k]} y="-44" width={end-mushroomEdges[k]} height="90" /></clipPath>
          <g transform="translate({(k-3)*20*split} {(k%2?2:-2)*split})">
            <use href="#{id}-turned{h}" clip-path="url(#{id}-sl{h}-{k})" />
            {#if split>0}<g transform="translate({end} 0) scale({split} 1)">{@render sliceFace(k)}</g>{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.25}<g transform="translate({135+44*wiped} {67+25*(ease(p,0,.06)-ease(p,.19,.25))}) rotate(-9) scale(.64)" opacity={1-ease(p,.19,.25)}>{@render towel(wiped*.55)}</g>
  {:else}<g opacity={1-ease(p,.96,1)}><ChefKnife transform="translate({mix(blade(n),blade(Math.min(6,n+1)),ease(f,.82,1))} {mix(baseY(n),baseY(Math.min(6,n+1)),ease(f,.82,1))-61*(1-down)}) rotate({-42-63*down}) scale(.76) translate(48 22)" /></g>{/if}
{/snippet}
{#snippet onions()}
  {#each [0,1] as i (i)}
    {@const t=part(p,i*.39,.58+i*.39)}
    <g transform="translate({i?107:-8} {i?63:-2}) scale(.69)"><OnionPrep action={t<.31?'peel':'dice'} progress={t<.31?part(t,0,.31):part(t,.31,1)} /></g>
  {/each}
{/snippet}
{#snippet sausage()}
  <path d="M-46 -15 Q-22 -13 -3 -12 Q19 -11 44 -15 Q55 -12 50 0 Q49 9 44 12 Q6 21 -40 14 Q-50 13 -50 3 Q-53 -6 -46 -15Z" fill="#ad6248" stroke="#784536" stroke-width="1.9" />
  <path d="M-43 -11 Q-23 -7 -7 -7 M6 -6 Q22 -4 36 -8 M-35 9 Q-16 14 -5 12" stroke="#d4916e" stroke-width="2.3" fill="none" />
  <ellipse cx="-45" cy="0" rx="6" ry="14" transform="rotate(7 -45 0)" fill="#d89777" stroke="#8d523d" stroke-width="1.6" />
  <path d="m-45 -8 2 1 m-5 5 1 -2 m1 8 2 -1" stroke="#f5d2a3" fill="none" stroke-width="2.4" />
{/snippet}
{#snippet diceMeats()}
  {@const t=part(p,.44,.95)*6}
  {@const n=Math.min(5,Math.floor(t))}
  {@const f=t-n}
  {@const done=n+Number(f>=.53)}
  {@const cross=Math.max(0,done-1)}
  {@const opened=ease(t,.53,.90)}
  {@const down=ease(f,.035,.53)-ease(f,.60,.84)}
  <g transform="translate(-8 9) scale(.68)"><CarbonaraCut progress={part(p,.025,.46)} /></g>
  <g transform="translate(113 57) scale(.68)">{@render board()}
    <defs><g id="{id}-link">{@render sausage()}</g></defs>
    <g transform="translate(159 119) scale(1.48 1.14)">
      {#each [0,1] as h (h)}
        <clipPath id="{id}-row{h}"><rect x="-54" y={h?0:-20} width="108" height="20" /></clipPath>
        <defs><g id="{id}-halfLink{h}"><use href="#{id}-link" clip-path="url(#{id}-row{h})" />
          <path d="M-49 0 Q1 .2 50 0" stroke="#e9b38e" stroke-width="1.8" opacity={opened} />
        </g></defs>
        <g transform="translate(0 {(h?6:-6)*opened})">
          {#if cross<5}<clipPath id="{id}-long{h}"><rect x={cross?sausageEdges[cross]:-54} y="-20" width="110" height="41" /></clipPath><use href="#{id}-halfLink{h}" clip-path="url(#{id}-long{h})" />{/if}
          {#each sausageEdges.slice(1) as edge,k (edge)}
            {#if k<cross || cross===5}
              {@const away=ease(t-1-Math.min(k,4),.53,.91)}
              <clipPath id="{id}-dice{h}-{k}"><rect x={sausageEdges[k]} y="-20" width={edge-sausageEdges[k]} height="41" /></clipPath>
              <g transform="translate({(k===5?4:(k-5)*3.2)*away} {(h?1:-1)*(2+k%2)*away})">
                <use href="#{id}-halfLink{h}" clip-path="url(#{id}-dice{h}-{k})" />
                {#if k<5}<path d="M{edge-1} {h?1:-10} v9" stroke="#e9ac82" stroke-width="2" opacity={away} />{/if}
              </g>
            {/if}
          {/each}
        </g>
      {/each}
    </g>
    {#if p>.40 && p<.99}
      {@const blade=(k:number)=>k?159+sausageEdges[k]*1.48:236}
      {@const shift=ease(f,.84,1)}
      <g opacity={ease(p,.40,.44)-ease(p,.95,.99)}><ChefKnife transform="translate({mix(blade(n),blade(Math.min(5,n+1)),shift)} {119+(n?24:0)-37*(1-down)}) rotate({n?255:165+90*shift}) scale({n?.76:1.92-1.16*shift}) translate(48 22)" /></g>
    {/if}
  </g>
{/snippet}

{#if step===3}{@render chopKraut()}
{:else if step===7}{@render onions()}
{:else if step===8}{@render mushrooms()}
{:else if step===15}{@render diceMeats()}{/if}
