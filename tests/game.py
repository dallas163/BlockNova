"""Run with python tests/game.py after installing Playwright and Chromium."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

html = Path(__file__).resolve().parents[1] / 'app/src/main/assets/index.html'
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    page = browser.new_page(viewport={'width': 390, 'height': 844}, has_touch=True)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: errors.append(m.text) if m.type == 'warning' and 'Error' in m.text else None)
    page.goto(html.as_uri())
    page.wait_for_function("document.getElementById('menu').classList.contains('active')")
    assert page.evaluate('performance.now()') >= 4900
    assert page.locator('#sky b').count() > 0
    page.click('#wardrobe')
    assert page.locator('[data-skin]').count() == 13
    for theme in [1,3,7,10,12]:
        page.click(f'[data-skin="{theme}"]')
        assert page.locator('#sample .piece-cell').count() == 24
        assert page.evaluate('localStorage.novaSkin') == '0'
        page.evaluate('window.handleAndroidBack()')
    page.click('#cancel')
    page.click('#adventure', timeout=5000)
    page.click('[data-level="1"]')
    page.click('#gap')
    page.click('#cancel')
    page.wait_for_timeout(400)
    assert page.locator('#goals').inner_text().endswith('0/3')
    assert page.locator('#tray [data-mark]').count() == 3
    for w,h in [(320,568),(360,720),(412,915),(390,844)]:
        page.set_viewport_size(dict(width=w,height=h))
        width=page.locator('#board').bounding_box()['width']
        assert width>=w*.95 and width<w,(w,h,width)
        assert page.locator('.slot .piece-cell').first.bounding_box()['width']>=(18 if w==320 else 22)
        assert page.evaluate("document.querySelector('#hint').getBoundingClientRect().bottom<=innerHeight+1")
    page.locator('.slot').first.tap()
    assert page.locator('#toast').inner_text() == 'Сюда нельзя!'
    assert page.locator('.filled').count() == 0
    page.wait_for_timeout(320)
    # Real pointer path, including a rejected overlap.
    def center(locator):
        box = locator.bounding_box()
        return (box['x']+box['width']/2,box['y']+box['height']/2)
    for i in [0,1]:
        page.mouse.move(*center(page.locator('.slot').nth(i).locator('[data-mark]')))
        page.mouse.down()
        x,y = center(page.locator('.cell').nth(27))
        page.mouse.move(x,y+108,steps=6)
        assert page.locator('.bad' if i else '.ghost').count()
        page.mouse.up()
        assert page.locator('.used').count()==1
    assert page.locator('.filled[data-mark]').count()==1
    # Inject deterministic boards only in this test page.
    source = html.read_text().split('<script>')[1].split('</script>')[0]
    source = source.replace("seedCubes('splashCubes',22)", "return;seedCubes('splashCubes',22)")
    page.mouse.move(*center(page.locator('.slot').nth(1)))
    page.mouse.down()
    page.mouse.move(110,480)
    page.evaluate("window.dispatchEvent(new Event('blur'))")
    page.mouse.up()
    assert page.locator('.used').count()==1
    assert page.locator('#dragShape').count()==0
    page.evaluate("document.body.innerHTML=document.body.innerHTML")
    page.evaluate(source.replace("return;seedCubes", """window.testRun=async()=>{
      const check=(v,msg)=>{if(!v)throw Error(msg)};
      const sleep=ms=>new Promise(r=>setTimeout(r,ms));
      for(let l=1;l<=99;l++){
        const m=mission(l);
        check(new Set(m.map(g=>g.mark)).size===m.length,'unique goals');
      }
      start('adventure',1);
      const one={cells:[[0,0]],mark:'★',color:colors[0]};
      pieces=[one,{...one},{...one}];renderTray();
      for(let j=1;j<N;j++)board[j][0]=board[0][j]=colors[1];
      render();
      check(linesFor(one,0,0).cells.size===15,'cross preview');
      place(one,0,0,0);
      check(busy&&goals[0].got===1&&linesCleared===2,'cross single credit');
      await sleep(420);
      check(!busy&&!board.flat().some(Boolean)&&score===205,'sweep');
      for(let j=1;j<N;j++)board[0][j]=colors[2];
      boardMarks[0][1]='★';render();
      place(pieces[1],0,0,1);
      await sleep(430);
      check(combo===2&&unlockedAdventure===2&&$('next'),'complete');
      start('classic',1,0);
      check(!goals.length&&pieces.every(p=>!p.mark),'classic');
      start('campaign',1);
      check(targetScore===450&&!goals.length,'campaign');
      start('daily',1,0);
      const initial=JSON.stringify([pieces,board]);
      start('daily',1,0);
      check(initial===JSON.stringify([pieces,board]),'repeatable daily');
      const pick=pieces[0],pos=bestPlacement(pick,board);
      place(pick,pos.x,pos.y,0);
      await sleep(410);
      const saved=readSave();
      check(saved.moves===1&&saved.pieces[0].used,'checkpoint');
      start('daily',1,0,saved);
      check(moves===1&&$('combo').textContent==='19','resume');
      moves=19;
      const next=pieces[1],spot=bestPlacement(next,board);
      place(next,spot.x,spot.y,1);
      await sleep(410);
      check(paused&&moves===20&&!readSave()&&+localStorage.novaDayBest>=score,'daily result');
      start('classic',1,0);
      board=board.map((row,y)=>row.map((_,x)=>(x+y)%2?colors[0]:null));
      pieces=pieces.map(p=>({...p,cells:[[0,0],[1,0]]}));
      charge=4;render();renderTray();checkMoves();
      check(!busy&&!paused,'allow last swap');
      exchange();
      check(charge===0&&pieces.some(canPlaceSomewhere),'rescue');
      start('adventure',99);
      check(board.flat().filter(Boolean).length===24,'layout');
      for(let l=2;l<=99;l++){
        board=board.map(r=>r.map(()=>null));layout(l);
        check(board.every(r=>!r.every(Boolean))&&board[0].every((_,x)=>!board.every(r=>r[x])),'no free clears');
      }
      start('classic',1,0);
      board=board.map((row,y)=>row.map((_,x)=>(x+y)%2?colors[0]:null));
      pieces=pieces.map(p=>({...p,cells:[[0,0],[1,0]]}));
      checkMoves();
      await sleep(350);
      check(paused&&$('again'),'no moves');
      start('adventure',3);
      const frozen=goals.find(g=>g.mark===ICE);
      check(frozen.need===1&&boardMarks.flat().filter(m=>m===ICE).length===1,'ice layout');
      check(pieces.every(p=>p.mark!==ICE),'no ice in tray');
      board=board.map(r=>r.map(()=>null));
      boardMarks=boardMarks.map(r=>r.map(()=>''));
      for(let j=1;j<N;j++)board[0][j]=colors[0];
      boardMarks[0][1]=ICE;
      pieces=[one,{...one},{...one}];renderTray();render();
      place(one,0,0,0);
      await sleep(420);
      check(frozen.got===1&&!paused&&!boardMarks.flat().includes(ICE),'ice independent of signs');
      check(readSave().goals.some(g=>g.mark===ICE&&g.got===1),'ice save');
      for(const g of goals)g.got=g.need;
      afterPlace();
      check(available(skins[1])&&$('modal').querySelector('[data-box="3"]'),'first chest');
      $('modal').querySelector('[data-box="3"]').click();
      $('modal').querySelector('[data-equip="3"]').click();
      check(skin===skins[1]&&!chest(3)&&!available(skins[2]),'claim once');
      for(let i=0;i<11;i++){
        adventureMap(i);
        const nodes=[...document.querySelectorAll('.trail button')];
        check(nodes.length===9&&nodes.every(n=>n.disabled===(+n.dataset.level>4)),'map gating');
      }
      start('adventure',99);finishRun(true);
      check(available(skins[12])&&$('modal').querySelector('[data-box="99"]'),'last chest');
      start('classic',1,0);
      board[0].fill(colors[0]);board[0][0]=null;
      pieces=[one,{...one},{...one}];renderTray();render();
      place(one,0,0,0);background();
      check(!busy&&paused&&readSave().score===119&&readSave().linesCleared===1,'suspend mid-clear');
      const old=localStorage[saveKey('classic')];
      localStorage.removeItem(saveKey('classic'));localStorage.novaSave=old;migrate();
      check(!localStorage.novaSave&&readSave().score===119,'legacy save');
      for(const mode of ['campaign','daily','adventure']){
        start(mode,1,0);
        const first=pieces[0],position=bestPlacement(first,board);
        place(first,position.x,position.y,0);
        background();
      }
      check(runs().length===4&&decodeSave(old).gameMode==='classic','independent saves');
      check(!decodeSave('{')&&!decodeSave(JSON.stringify({...readSave(),pieces:[null,null,null]})),'bad storage');
      requestStart('campaign',2);
      check($('keepRun')&&$('restartRun'),'overwrite guard');
      $('keepRun').click();
      check(gameMode==='campaign'&&moves===1&&campaignLevel===1,'resume selected run');
      finishRun(false);
      check(runs().length===3&&!localStorage[saveKey('campaign')],'remove only finished run');
      start('campaign',19);finishRun(true);
      check(!film&&$('next'),'no early ending');
      start('campaign',20);finishRun(false);
      check(!film&&!$('replay'),'no film on loss');
      start('campaign',20);score=targetScore;afterPlace();check(!film,'special goals');goals.forEach(g=>g.got=g.need);afterPlace();
      check(film&&!$('movie').hidden&&$('replay'),'movie on win');
      await sleep(100);
      background();check(film.paused,'film pause');foreground();
      window.handleAndroidBack();check(!film&&$('movie').hidden,'skip');
      $('replay').click();check(film,'replay');film.elapsed=16.1;
      await sleep(160);check(!film&&$('toMenu'),'automatic finish');
      $('toMenu').click();$('campaign').click();$('watch').click();check(film,'chapter replay');$('skipMovie').click();
      check(starCount('campaign',20)>0,'winning stars');
      const personalBest=starCount('campaign',20);
      start('campaign',20);finishRun(false);
      check(starCount('campaign',20)===personalBest,'loss does not erase stars');
      start('campaign',10);
      check(goals[0].need===4&&pieces.every(p=>!p.mark),'bomb mission');
      board[1].fill(colors[0]);board[1][0]=null;
      board[3][4]=colors[0];render();
      const single={cells:[[0,0]],mark:'',color:colors[0]};
      check(linesFor(single,0,1).cells.has(28),'chain blast preview');
      place(single,0,1,0);background();
      check(!board[3][4]&&goals[0].got===2,'two bombs counted once each');
      start('campaign',15);
      board[2].fill(colors[0]);board[2][0]=null;render();
      place(single,0,2,0);background();
      check(board[2][1]&&!boardMarks[2][1]&&goals[0].got===2,'chains leave blocks');
      const special=decodeSave(localStorage[saveKey('campaign')]);
      resumeGame(special);
      check(goals[0].got===2&&boardMarks[5][1]===LINK,'resume special level');
      start('campaign',5);
      board[1].fill(colors[0]);board[1][0]=null;render();
      place(single,0,1,0);background();
      check(score===79&&goals[0].got===1,'gold bonus');
      stats.last=stamp()-1;stats.streak=6;stats.tickets=0;
      claimGift();claimGift();
      check(stats.tickets===4&&stats.streak===7,'gift once');
      stats.last=stamp()-2;check(rewardDay()===1,'streak resets after break');
      start('classic',1,0);moves=1;exchange();
      check(stats.tickets===3&&loadProfile().tickets===3,'reserve swap');
      start('daily',1,0);moves=1;exchange();
      check(stats.tickets===3,'no reserve in daily');
      day-=1;saveRun();
      check(decodeSave(localStorage[saveKey('daily')]).day===day,'midnight resume');
      lang='en';show('menu');updateMenu();hideModal();
      for(const open of [profile,wardrobe,()=>adventureMap(1),()=>$('settings').click(),()=>$('campaign').click()]){
        open();check(!/[а-яё]/i.test($('modal').innerText),'English modal');
      }
      lang='ru';
      const t=performance.now();
      for(let j=0;j<20;j++)smartBatch();
      return (performance.now()-t)/20;
    };return;seedCubes"""))
    print('Mean batch time (ms)',page.evaluate('testRun()'))
    assert not errors,errors
    browser.close()
