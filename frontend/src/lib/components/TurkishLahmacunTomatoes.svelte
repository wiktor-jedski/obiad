<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, sieve, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { veg } from './TurkishLahmacunFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fruit=[103,217], xs=[76,130,190,244], sides=[-1,1], cols=[-23,-13,-4,5,14,23], rows=[-18,-5,5,18];
  const pieces=sites((cols.length-1)*(rows.length-1)).sort((a,b)=>a.x-b.x);
</script>

{#snippet blade(x:number,y:number,angle:number,scale=.55)}<ChefKnife transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(48 22)"/>{/snippet}
{#snippet half()}
  <path d="M-21 -2 Q-19 -13 -10 -14 Q-4 -17 0 -13 Q8 -18 15 -12 Q24 -8 21 3 Q19 12 7 15 Q-8 19 -17 10 Q-22 6 -21 -2Z" fill="#ed9271" stroke="#b45d49"/>
  <path d="M-17 0Q-16 -9 -6 -10Q0 -8 -2 -1Q-6 7 -14 6Q-18 5 -17 0Z M2 4Q5 -8 14 -8Q20 -5 16 2Q12 10 5 10Q0 10 2 4Z" fill="#ce7457" stroke="#e8a27a" stroke-width="1.7"/>
  <path d="M-12 11 Q-6 14 2 12 M-18 -5 l3 -4" fill="none" stroke="#ffd0a4" stroke-width="1.5"/>
{/snippet}
{#snippet pulp()}
  <path d="M-15 -1q2 -6 9 -5q5 -2 6 3q5 -6 12 -5q6 2 1 8q-8 7 -14 2q-10 5 -14 -3Z" fill="#da7750" stroke="#b66c45" stroke-width="1"/>
  <path d="M-12 -1l2 -1m3 2 2 -1m10 3 2 -1m1 -4 2 -1" stroke="#ffdb91" stroke-width="2.3"/>
{/snippet}
{#snippet core()}
  <path d="M-5 -3Q0 -7 5 -4L.8 4Z" fill="#efc195" stroke="#ae7858" stroke-width="1"/><path d="M-3 -4l3 -2 3 1" stroke="#70724a" fill="none"/>
{/snippet}
{#if step===9}
  {@const hot=ease(p,.09,.255)}
  {@const carry=ease(p,.34,.47)}
  {@const tilt=ease(p,.45,.54)}
  {@const drain=ease(p,.51,.67)}
  {@const bx=138+54*carry}
  {@const by=123-45*carry}
  {@const a=34*tilt*Math.PI/180}
  {@render basin()}
  <g transform="translate(218 125) scale(.80)">{@render sieve()}</g>
  {#each [-22,-10,5,20] as dx (dx)}<path d="M{218+dx} 151l-1 13" stroke="#94c4ca" stroke-width="2.3" opacity={ease(p,.52,.56)-ease(p,.65,.71)}/>{/each}
  {#if p<.73}<g transform="translate({bx} {by}) rotate({34*tilt}) scale(.83) translate(-71 0)" opacity={1-ease(p,.64,.73)}>
    {@render bowl()}<ellipse rx={63*hot*(1-drain)} ry={13*hot*(1-drain)} fill="#a2cacf" stroke="none"/>
  </g>{@render stream(bx,by,211,124,'#98c9d0',5,ease(p,.49,.55)-ease(p,.64,.69))}{/if}
  {#each [-1,1] as side,j (side)}
    {@const at=.535+.052*j}
    {@const slide=1-ease(p,at-.075,at)}
    {@const drop=ease(p,at,at+.095)}
    {@const dx=(-58+side*22)*slide}
    {@const dy=-6*slide}
    {@const peel=ease(p,.70+j*.11,.86+j*.11)}
    <g transform="translate({mix(bx+dx*Math.cos(a)-dy*Math.sin(a),218+side*23,drop)} {mix(by+dx*Math.sin(a)+dy*Math.cos(a),118+side*3,drop*drop)}) scale(.72)">
      {@render tomato(1)}
      {#if peel<1}<clipPath id="{id}-skin{j}"><rect x={-30+66*peel} y="-26" width="66" height="52"/></clipPath><g clip-path="url(#{id}-skin{j})">{@render tomato(0)}</g>{/if}
      {#if peel>0}<g transform="translate({mix(-22,side<0?-50:48,peel)} {mix(-10,28,peel)-20*Math.sin(peel*Math.PI)}) rotate({-17+37*peel}) scale({.25+.75*peel})">
        <path d="M-3 1Q-15 -7 -8 -17Q-1 -24 7 -15Q10 -10 6 -7Q4 -17 -2 -14Q-9 -10 2 -2Q14 7 7 15Q1 19 -7 13Q7 16 3 7Z" fill="#ce5340" stroke="#93443a"/>
      </g>{/if}
      <path d="M-24 6Q0 16 26 6Q20 21 2 21Q-13 25 -24 6Z" fill="#c9dcd5" stroke="none" opacity={.6*hot*(1-drain)}/>
    </g>
  {/each}
  {#if p<.34}
    {@const tip=ease(p,.012,.09)-ease(p,.25,.32)}
    {@render stream(111,55,89,120,'#98c8ce',4.5,ease(p,.08,.105)-ease(p,.25,.28))}
    <g opacity={1-ease(p,.28,.34)} transform="translate(111 55) rotate({-44*tip}) scale(.57) translate(66 42)">{@render kettle(.8*(1-hot),1,p,`${id}-kettle`,tip)}</g>
  {/if}
  {#if hot>0 && drain<1}<g transform="translate({bx-52} {by-22})">{@render steam(p,hot*(1-drain))}</g>{/if}
{:else if step===10}
  {@const slit=2*part(p,.025,.285)}
  {@const trim=4*part(p,.31,.59)}
  {@const scoop=4*part(p,.60,.965)}
  {@render board()}
  <g transform="translate(156 53) scale(.60 .57)">{@render bowl()}</g>
  {#each fruit as x,j (x)}
    {@const f=slit-j}
    {@const open=ease(f,.50,.92)}
    {#each sides as sign,h (sign)}
      {@const i=2*j+h}
      {@const cx=mix(x,xs[i],open)}
      {@const remove=ease(trim-i,.55,.88)}
      {@const lift=ease(scoop-i,.30,.75)}
      {#if open<1}<clipPath id="{id}-half{i}"><rect x={h?0:-35} y="-28" width="35" height="58"/></clipPath>
        <g transform="translate({cx} 125) rotate({sign*38*open})" opacity={1-open}><g clip-path="url(#{id}-half{i})">{@render tomato(1)}</g></g>
      {/if}
      {#if open>0}
        <g transform="translate({cx} 125)" opacity={open}>{@render half()}</g>
        <g transform="translate({mix(cx,132+8*i,remove)} {mix(115,50,remove)-15*Math.sin(Math.PI*remove)}) scale(.85)" opacity={open}>{@render core()}</g>
        <g transform="translate({mix(cx,144+8*i,lift)} {mix(125,52,lift)-18*Math.sin(Math.PI*lift)}) scale({.88-.32*lift})" opacity={open}>{@render pulp()}</g>
      {/if}
    {/each}
  {/each}
  {#if p<.302}
    {@const k=Math.min(1,Math.floor(slit))}
    {@const f=slit-k}
    <g opacity={1-ease(p,.28,.30)}>{@render blade(mix(fruit[k],fruit[1],ease(f,.76,1)),88+55*(part(f,.04,.5)-ease(f,.57,.76)),-104)}</g>
  {:else if p<.60}
    {@const k=Math.min(3,Math.floor(trim))}
    {@const f=trim-k}
    {@const cut=part(f,.08,.55)}
    <g opacity={ease(p,.302,.31)-ease(p,.585,.60)}>{@render blade(xs[k]-6+12*cut,111+7*Math.sin(Math.PI*cut)-14*(1-ease(f,0,.08)+ease(f,.55,.90)),-55+62*cut,.40)}</g>
  {:else if p<.995}
    {@const k=Math.min(3,Math.floor(scoop))}
    {@const f=scoop-k}
    {@const lift=ease(f,.30,.75)}
    <g transform="translate({mix(xs[k],144+8*k,lift)} {mix(126,53,lift)-18*Math.sin(Math.PI*lift)-18*(1-ease(f,.03,.20))}) rotate({12+30*lift}) scale(.57)" opacity={ease(f,.005,.12)-ease(f,.81,1)}>{@render spoon()}<g transform="scale(.86 .70)" opacity={ease(f,.22,.30)-ease(f,.74,.80)}>{@render pulp()}</g></g>
  {/if}
{:else if step===11}
  {@render board()}
  {@const time=4*part(p,.012,.965)}
  <defs><g id="{id}-wall">{@render half()}</g></defs>
  {#each xs as x,i (x)}
    {@const t=6*part(time-i)}
    <g transform="translate({x} 125)">
      {#each rows.slice(1) as bottom,r (bottom)}
        {@const gap=(r===0?-3*ease(t,.57,.92):r===2?3*ease(t,1.57,1.92):0)}
        {#each cols.slice(1) as right,c (right)}
          {@const contact=2+Math.min(c,3)+.09+.55*(bottom+gap+25)/50}
          {@const free=ease(t,contact,contact+.20)}
          <clipPath id="{id}-wall{i}-{r}-{c}"><rect x={cols[c]} y={rows[r]} width={right-cols[c]} height={bottom-rows[r]}/></clipPath>
          {@const dx=(cols[c]+right)/2}
          {@const dy=(rows[r]+bottom)/2}
          {@const piece=pieces[c*3+r]}
          <g transform="translate({mix(dx,28*piece.x,free)} {mix(dy+gap,22*piece.y+(i%2?4:-4),free)}) rotate({piece.angle*free})">
            {#if free<1}<g transform="translate({-dx} {-dy})" opacity={1-free}><use href="#{id}-wall" clip-path="url(#{id}-wall{i}-{r}-{c})"/></g>{/if}
            {#if free>0}<g opacity={free} transform="scale({r===1?1.32:1.04} {c===0||c===4?.92:1.16})">{@render veg(0,piece.i)}</g>{/if}
          </g>
        {/each}
      {/each}
      {#if time>=i && time<i+1}
        {@const k=Math.min(5,Math.floor(t))}
        {@const f=t-k}
        {@const down=part(f,.09,k<2?.57:.64)-ease(f,.68,.87)}
        <g opacity={ease(f,0,.08)-ease(f,.88,1)}>{@render blade(k<2?-24+49*down:cols[k-1],k<2?rows[k+1]:-25+50*down,k<2?169:-103,k<2?.37:.44)}</g>
      {/if}
    </g>
  {/each}
{/if}
