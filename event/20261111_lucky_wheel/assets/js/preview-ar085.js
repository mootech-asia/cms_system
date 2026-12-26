/*
 * AR-085 opt-in visual candidate. Uses the existing game and reward data.
 * Default and game-centre reward pools retain their original semantics.
 */
(function(){
  'use strict';
  const gui=new URLSearchParams(location.search).get('gui');
  if(gui!=='ar085-v4' && gui!=='ar085-v5')return;
  const cfg=window.EVENT_CONFIG;
  const v4Map={"lucky_wheel_IMG008_icon-cash.svg":"assets/images/preview_ar085/lucky_wheel_IMG201_icon-cash-ar085-v4.png","lucky_wheel_IMG013_icon-spin.svg":"assets/images/preview_ar085/lucky_wheel_IMG202_icon-spin-ar085-v4.png","lucky_wheel_IMG007_icon-bonus.svg":"assets/images/preview_ar085/lucky_wheel_IMG203_icon-bonus-ar085-v4.png","lucky_wheel_IMG011_icon-points.svg":"assets/images/preview_ar085/lucky_wheel_IMG204_icon-points-ar085-v4.png","lucky_wheel_IMG009_icon-coin.svg":"assets/images/preview_ar085/lucky_wheel_IMG205_icon-coin-ar085-v4.png","lucky_wheel_IMG010_icon-gift.svg":"assets/images/preview_ar085/lucky_wheel_IMG206_icon-gift-ar085-v4.png","lucky_wheel_IMG014_icon-thanks.svg":"assets/images/preview_ar085/lucky_wheel_IMG207_icon-thanks-ar085-v4.png"};
  const map=gui==='ar085-v5'?Object.fromEntries(Object.entries(v4Map).map(([k,v])=>[k,v.replace(/IMG20([1-7])_([^/]+)-ar085-v4\.png/,'IMG21$1_$2-ar085-v5.png')])):v4Map;
  const images={"auto_normal":"assets/images/preview_ar085/lucky_wheel_IMG101_auto-normal-ar085-v4.png","auto_on":"assets/images/preview_ar085/lucky_wheel_IMG102_auto-on-ar085-v4.png","auto_disabled":"assets/images/preview_ar085/lucky_wheel_IMG103_auto-disabled-ar085-v4.png","fast_normal":"assets/images/preview_ar085/lucky_wheel_IMG104_fast-normal-ar085-v4.png","fast_on":"assets/images/preview_ar085/lucky_wheel_IMG105_fast-on-ar085-v4.png","fast_disabled":"assets/images/preview_ar085/lucky_wheel_IMG106_fast-disabled-ar085-v4.png","skip_normal":"assets/images/preview_ar085/lucky_wheel_IMG107_skip-normal-ar085-v4.png","skip_on":"assets/images/preview_ar085/lucky_wheel_IMG108_skip-on-ar085-v4.png","skip_disabled":"assets/images/preview_ar085/lucky_wheel_IMG109_skip-disabled-ar085-v4.png","shop":"assets/images/preview_ar085/lucky_wheel_IMG110_shop-ar085-v4.png","primary":"assets/images/preview_ar085/lucky_wheel_IMG111_primary-ar085-v4.png","program_panel":"assets/images/preview_ar085/lucky_wheel_IMG112_program-panel-ar085-v4.png","program_title":"assets/images/preview_ar085/lucky_wheel_IMG113_program-title-ar085-v4.png","result_normal":"assets/images/preview_ar085/lucky_wheel_IMG114_result-normal-ar085-v4.png","result_grand":"assets/images/preview_ar085/lucky_wheel_IMG115_result-grand-ar085-v4.png","result_retry":"assets/images/preview_ar085/lucky_wheel_IMG116_result-retry-ar085-v4.png","secondary":"assets/images/preview_ar085/lucky_wheel_IMG117_secondary-ar085-v4.png","close":"assets/images/preview_ar085/lucky_wheel_IMG118_close-ar085-v4.png"};
  document.documentElement.dataset.gui=gui;
  cfg.previewArt=images;
  cfg.eventId+='__ar085_preview';
  cfg.dailyKey+='__ar085_preview';
  cfg.images.btnPrimary=images.primary;
  cfg.images.cardFrame=images.program_panel;
  cfg.images.cardTitle=images.program_title;
  cfg.images.modalBg=images.result_normal;
  Object.keys(images).forEach(k=>cfg.images['ar085_'+k]=images[k]);
  // Map only known existing CMS Lucky Wheel icon filenames, not arbitrary server art or hub rewards.
  cfg.defaultContent.prizes.forEach(p=>{const key=p.icon.split('/').pop();if(map[key])p.icon=map[key]});
  const link=document.createElement('link');link.rel='stylesheet';link.href='assets/css/preview-ar085.css?v=2';document.head.append(link);
  // No real store navigation while inspecting this art preview.
  document.addEventListener('click',e=>{if(e.target.closest('#btnShop'))e.preventDefault()},true);
})();