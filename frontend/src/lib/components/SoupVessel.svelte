<svelte:options namespace="svg" />

<script lang="ts">
  let { fill = "#897665" }: { fill?: string } = $props();
</script>

<g
  stroke="#342d27"
  stroke-width="2.5"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  <path
    d="M100 120 C72 107 66 116 75 127 Q81 135 100 136 M220 120 C248 107 254 116 245 127 Q239 135 220 136"
    fill="none"
    stroke-width="7.5"
  />
  <path
    d="M100 120 C72 107 66 116 75 127 Q81 135 100 136 M220 120 C248 107 254 116 245 127 Q239 135 220 136"
    fill="none"
    stroke="#df9565"
    stroke-width="3"
  />
  <path
    d="M95 112 L99 147 C101 158 126 164.8 160 164.8 S219 158 221 147 L225 112Z"
    fill="#be6048"
  />
  <path
    d="M103 128 L105 144 Q106 149 112 151 M117 153 L123 155"
    stroke="#efab82"
    stroke-width="3"
    fill="none"
  />
  <path
    d="M182 158 Q204 156 214 147"
    fill="none"
    stroke="#934735"
    stroke-width="2"
  />
  <ellipse cx="160" cy="112" rx="65" ry="19" fill="#f2c49c" />
  <ellipse cx="160" cy="112" rx="61.3" ry="15.7" {fill} stroke-width="1.5" />
</g>
