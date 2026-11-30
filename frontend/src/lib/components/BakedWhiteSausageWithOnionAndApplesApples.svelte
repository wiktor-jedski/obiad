<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { towel, shower } from './RatatouilleFood.svelte';
  import { apple, wedge, core } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fruit=[0,1], bearings=[0,90,45,135];
  const polar=(a:number,r:number)=>[r*Math.sin(a),-r*Math.cos(a)];
  const sectors=Array.from({length:8},(_,i)=>{
    const a=i*Math.PI/4,b=a+Math.PI/4;
    const start=polar(a,56),end=polar(b,56),[x,y]=polar((a+b)/2,1);
    return {i,x,y,mask:`M0 0 L${start} A56 56 0 0 1 ${end}Z`};
  });
  function separation(x:number,y:number,t:number) {
    let dx=0,dy=0;
    for (let j=0;j<bearings.length;j++) {
      const a=bearings[j]*Math.PI/180,nx=Math.cos(a),ny=Math.sin(a);
      const d=Math.sign(x*nx+y*ny)*ease(t,j+.50,j+.86)*1.8;
      dx+=nx*d; dy+=ny*d;
    }
    return [dx,dy];
  }
  const base=(h:number)=>87+h*144;
  const targetX=(h:number,i:number)=>60+h*118+i%4*28.5;
  const targetY=(i:number)=>104+Math.floor(i/4)*45;
</script>

{#snippet wash()}
  {@const cross=ease(p,.23,.33)}
  {@const dry=ease(p,.53,.64)}
  {@const wipe=part(p,.61,.955)*2}
  {@const w=Math.min(1,Math.floor(wipe))}
  {@const f=wipe-w}
  {@const tap=ease(p,.03,.095)-ease(p,.475,.55)}
  {@const lift=Math.sin(Math.PI*dry)}
  <ellipse cx={157-55*cross} cy="171" rx="97" ry="9" fill="#8ba8ab" stroke="#58767e" opacity={1-dry} />
  <g transform="translate({157-55*cross} {131+65*dry}) scale(1.17 .91)" opacity={1-dry}>{@render sieve()}</g>
  <g transform="translate(162 {181-39*dry}) scale(1.52 .74)" opacity={dry}>{@render towel(0)}</g>
  {#each fruit as h (h)}
    {@const washed=ease(p,h?.295:.065,h?.49:.22)}
    {@const contact=ease(wipe-h,.21,.76)}
    {@const x=mix(126+h*59-59*cross,116+h*90,dry)}
    <g transform="translate({x} {mix(107,117,dry)-24*lift}) rotate({(h?1:-1)*10*Math.sin(washed*Math.PI)}) scale(.86)">
      {@render apple(h)}
      <path d="M-14 -7 l3 1 m12 6 3 -2 m-9 13 3 -.5" fill="none" stroke="#795737" stroke-width="2.5" opacity={1-washed} />
      <g fill="#d5f1ee" stroke="#7aa9ae" stroke-width=".8" opacity={washed*(1-contact)}>
        <path d="M-17 -5 q-5 7 -1 8 q5 -.4 1 -8Z M6 2 q-3 5 .4 5 q2 0 -.4 -5Z M15 -9 q-4 6 0 6 q3 -1 0 -6Z" />
      </g>
    </g>
  {/each}
  <g opacity={1-dry}>{@render shower(128,25,48,tap)}</g>
  {#if p>=.55 && p<.99}
    {@const touch=ease(f,.04,.22)-ease(f,.77,1)}
    {@const slip=ease(f,.79,1)}
    {@const x=116+90*w+(w===0?90*slip:0)+13*Math.sin(f*3*Math.PI)*touch}
    <g transform="translate({x} {80+25*touch-24*(1-ease(p,.55,.63))-27*ease(p,.94,.99)}) rotate({15-29*touch}) scale(.54 .66)" opacity={ease(p,.55,.63)-ease(p,.94,.99)}>{@render towel(part(wipe/2))}</g>
  {/if}
{/snippet}

{#snippet crown(h:number)}
  <path d="M-5 -29 Q8 -34 21 -24 C34 -14 36 3 28 17 Q19 32 4 33 Q-13 35 -26 22 Q-37 11 -32 -6 C-30 -20 -20 -30 -5 -29Z" fill={h?'#c45336':'#bc4037'} stroke="#703d29" />
  <path d="M-26 -5 Q-25 -18 -14 -22 M-26 1 l1 4" fill="none" stroke="#f29c72" stroke-width="3" />
  <path d="M-10 -.5 Q-3 -8 6 -4 M11 3 Q7 9 -.5 7" fill="none" stroke="#953e28" stroke-width="1.7" />
  <path d="M-2 2 l4 -13 3 1 -4 13Z" fill="#785539" stroke="#5d402c" stroke-width="1.2" />
{/snippet}

{#snippet cut()}
  {@const chop=part(p,.03,.46)*8}
  {@const k=Math.min(7,Math.floor(chop))}
  {@const f=chop-k}
  {@const flip=ease(p,.46,.59)}
  {@const trimming=part(p,.60,.735)+15*part(p,.735,.965)}
  {@const n=Math.min(15,Math.floor(trimming))}
  {@const tf=trimming-n}
  {@render board()}
  <defs>
    {#each fruit as h (h)}<g id="{id}-crown-{h}">{@render crown(h)}</g>{/each}
    {#each sectors as s (s.i)}<clipPath id="{id}-radial-{s.i}"><path d={s.mask} /></clipPath>{/each}
    <clipPath id="{id}-ridge"><path d="M-22 -26 H22 V-4.6 H-22Z" /></clipPath>
  </defs>
  {#each fruit as h (h)}
    {@const time=chop-h*4}
    {#if time<.5}<use href="#{id}-crown-{h}" transform="translate({base(h)} 118)" />{/if}
    {#each sectors as s (s.i)}
      {@const index=h*8+s.i}
      {@const offset=separation(s.x,s.y,time)}
      {@const x=mix(base(h)+s.x*21+offset[0],targetX(h,s.i),flip)}
      {@const y=mix(118+s.y*21+offset[1],targetY(s.i),flip)}
      {@const snip=ease(trimming-index,.57,.97)}
      <g transform="translate({x} {y})">
        {#if time>=.5 && flip<1}
          <g opacity={1-flip} transform="rotate({(s.i%2?1:-1)*25*flip}) translate({-s.x*21} {-s.y*21})">
            <use href="#{id}-crown-{h}" clip-path="url(#{id}-radial-{s.i})" />
          </g>
        {/if}
        {#if flip>0}
          <g transform="scale(.68 .83)" opacity={flip}>
            {@render wedge()}
            <g transform="translate({-5*snip} {-12*snip}) rotate({-17*snip})" clip-path="url(#{id}-ridge)">{@render core()}</g>
          </g>
        {/if}
      </g>
    {/each}
  {/each}
  {#if p<.53}
    {@const h=Math.floor(k/4)}
    {@const a=bearings[k%4]}
    {@const d=ease(f,.075,.50)-ease(f,.6,.87)}
    {@const rad=a*Math.PI/180}
    {@const slide=ease(f,.87,1)}
    {@const next=Math.min(7,k+1)}
    {@const na=bearings[next%4]*Math.PI/180}
    {@const x=mix(base(h)-36*Math.sin(rad),base(Math.floor(next/4))-36*Math.sin(na),slide)}
    {@const y=mix(118+36*Math.cos(rad),118+36*Math.cos(na),slide)}
    <g opacity={1-ease(p,.46,.53)}><ChefKnife transform="translate({x+5*(1-d)} {y-26*(1-d)}) rotate({mix(a,bearings[next%4],slide)-90}) scale(.86) translate(48 22)" /></g>
  {:else if p>.56 && p<1}
    {@const next=Math.min(15,n+1)}
    {@const tx=targetX(Math.floor(n/8),n%8)}
    {@const ty=targetY(n%8)}
    {@const move=ease(tf,.76,1)}
    {@const draw=ease(tf,.19,.57)}
    {@const contact=ease(tf,.04,.19)-ease(tf,.60,.76)}
    {@const direction=n<8?1:-1}
    {@const angle=mix(n<8?-16:-164,next<8?-16:-164,move)}
    <g opacity={ease(p,.56,.60)-ease(p,.968,1)}><ChefKnife transform="translate({mix(tx+direction*(-8+16*draw),targetX(Math.floor(next/8),next%8)-(next<8?8:-8),move)} {mix(ty,targetY(next%8),move)-4-17*(1-contact)}) rotate({angle}) scale(.48) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===4}{@render wash()}{:else if step===5}{@render cut()}{/if}
