<!DOCTYPE html>
<html>
<head>
<style>
    body { background: #008080; font: 11px Tahoma; margin: 0; overflow: hidden; }
    .win { position: absolute; background: #c0c0c0; border: 2px outset #fff; width: 250px; z-index: 100; box-shadow: 2px 2px 5px #000; }
    .bar { background: #000080; color: white; padding: 2px 5px; font-weight: bold; display: flex; justify-content: space-between; cursor: move; }
    .content { padding: 8px; background: white; height: 180px; overflow: auto; }
    button { padding: 3px 8px; cursor: pointer; }
    .icon { cursor: pointer; color: white; margin: 10px; display: inline-block; text-align: center; }
    #gallery { position: absolute; right: 10px; top: 50px; width: 150px; background: #c0c0c0; border: 2px outset #fff; padding: 5px; }
</style>
</head>
<body>

<div style="background:#000080; color:white; padding:5px; font-weight:bold;">Windows XP - Escritorio</div>

<div class="icon" onclick="openW('calc')">🧮<br>Calc</div>
<div class="icon" onclick="openW('paint')">🎨<br>Paint</div>
<div class="icon" onclick="openW('notes')">📝<br>Notas</div>
<div class="icon" onclick="openW('ie')">🌐<br>IE</div>

<div id="gallery"><b>Galería (Guardados):</b><div id="list"></div></div>

<script>
const temas = ["Cómo bajar música en Limewire", "Trucos de GTA Vice City", "MSN Messenger", "Nokia 3310", "Harry Potter", "Lord of the Rings", "Shrek", "Windows XP", "Britney Spears", "Eminem", "Linkin Park", "Napster", "ICQ", "Flash games", "Minijuegos", "Msn Spaces", "Spider-Man", "Star Wars", "Matrix", "iPod", "Sony Ericsson", "Winamp", "KaZaA", "RealPlayer", "Tamagotchi", "Pokemon", "Digimon", "Dragon Ball", "Friends", "Lost", "24", "The Sims", "Half-Life", "Counter Strike", "Diablo II", "Final Fantasy", "Blink 182", "Avril Lavigne", "Justin Timberlake", "Christina Aguilera", "Xbox", "PS2", "GameCube", "GameBoy Advance", "eBay", "Amazon", "Hotmail", "Yahoo Mail", "Ask Jeeves", "AltaVista", "Lycos", "GeoCities", "MySpace", "Photobucket", "Camfrog", "mIRC", "DVDs", "Burning CDs", "Floppy disks", "Dial-up internet", "Screen savers", "WinRAR", "AOL", "Netscape", "Windows Media Player", "Encarta", "MTV", "Big Brother", "Survivor", "American Idol"];

function openW(id) {
    const w = document.createElement('div'); w.className = 'win'; w.style.top = '50px'; w.style.left = '50px';
    let html = `<div class="bar"><span>${id.toUpperCase()}</span><span onclick="this.parentElement.parentElement.remove()" style="cursor:pointer">X</span></div><div class="content">`;
    
    if(id=='calc') {
        html += `<input id="d" style="width:230px; text-align:right; margin-bottom:5px;"><br>`;
        [7,8,9,'/',4,5,6,'*',1,2,3,'-',0,'C','+','='].forEach(n => html += `<button onclick="${n=='='?'d.value=eval(d.value)':n=='C'?'d.value=\'\'':'d.value+=\''+n+'\''}">${n}</button>`);
    } else if(id=='paint') {
        html += `<input type="color" id="clr"> <button id="btnClr">Borrar</button> <button id="btnSave">Guardar en Galería</button><br><canvas id="c" width="230" height="150" style="border:1px solid #000; cursor:crosshair; margin-top:5px;"></canvas>`;
    } else if(id=='notes') {
        html += `<textarea style="width:230px; height:150px"></textarea>`;
    } else if(id=='ie') {
        html += `Búsqueda clásica:<br><select id="s" style="width:230px"></select><br><button onclick="window.open('https://www.google.com/search?q='+document.getElementById('s').value)">Ir</button>`;
    }
    
    w.innerHTML = html + `</div>`; document.body.appendChild(w);
    
    // Lógica específica
    if(id=='paint') {
        const c = w.querySelector('canvas'); const ctx = c.getContext('2d'); let d = false;
        ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.lineWidth = 2;
        w.querySelector('#btnClr').onclick = () => ctx.clearRect(0, 0, c.width, c.height);
        w.querySelector('#btnSave').onclick = () => {
            const img = document.createElement('img');
            img.src = c.toDataURL();
            img.style.width = '100px'; img.style.border = '1px solid black'; img.style.margin = '5px';
            document.getElementById('list').appendChild(img);
        };
        c.onmousedown=(e)=>{d=true; ctx.beginPath(); ctx.moveTo(e.offsetX,e.offsetY);};
        c.onmouseup=()=>d=false;
        c.onmousemove=(e)=>{if(d){ctx.strokeStyle=document.getElementById('clr').value; ctx.lineTo(e.offsetX,e.offsetY); ctx.stroke();}};
    } else if(id=='ie') {
        const s = w.querySelector('#s');
        temas.forEach(t => s.innerHTML += `<option>${t}</option>`);
    }
}
</script>
</body>
</html>
