import tkinter as tk
from tkinter import ttk, filedialog, colorchooser, messagebox
import json, os, sys, time, ctypes, re
from pathlib import Path
from reader import decode_book, next_chunk, previous_chunk, save_atomic
BASE=Path.home()/'Library'/'Application Support'/'GhostRead'
BASE.mkdir(parents=True,exist_ok=True)
FILE=BASE/'state.json'
DEFAULT=dict(book='',pos=0,positions={},x=200,y=150,width=750,height=32,font='PingFang SC',size=12,fg='#333333',bg='#ffffff',transparent=True,auto_color=True,hover=False,auto=True,speed=15,mode='line',delay=300)
class App:
 def __init__(self):
  self.s=DEFAULT.copy()
  try: self.s.update(json.loads(FILE.read_text(encoding='utf-8')))
  except Exception: pass
  self.root=tk.Tk(); self.root.title('GhostRead · 隐喻 · 来源：GitHub / Mellisa0402'); self.root.geometry('510x570'); self.root.protocol('WM_DELETE_WINDOW',self.close)
  self.text=''; self.play=False; self.armed=False; self.visible=False; self.last=time.monotonic(); self.entered=None; self.hotkeys=[]; self.win=sys.platform=='win32'; self.drag=None; self.error=''
  self.overlay=tk.Toplevel(self.root); self.overlay.withdraw(); self.overlay.overrideredirect(True); self.overlay.attributes('-topmost',True)
  self.label=tk.Label(self.overlay,anchor='w',justify='left',padx=4,pady=0); self.label.pack(fill='both',expand=True)
  self.label.bind('<ButtonPress-1>',self.drag_start); self.label.bind('<B1-Motion>',self.drag_move); self.label.bind('<ButtonRelease-1>',self.drag_end)
  self.vars={}; self.build(); self.load(self.s['book'],False); self.apply(); self.register(); self.tick(); self.root.after(2000,self.periodic)
 def build(self):
  f=ttk.Frame(self.root,padding=16); f.pack(fill='both',expand=True)
  ttk.Label(f,text='GhostRead  /  隐喻',font=('PingFang SC',20,'bold')).pack(anchor='w'); ttk.Label(f,text='本地阅读 · 连续单行 · 自动续读').pack(anchor='w',pady=(0,12))
  self.status=tk.StringVar(); ttk.Label(f,textvariable=self.status,wraplength=460).pack(anchor='w',pady=5)
  row=ttk.Frame(f); row.pack(fill='x'); ttk.Button(row,text='导入 TXT',command=self.open).pack(side='left'); ttk.Button(row,text='显示 / 隐藏',command=self.toggle).pack(side='left'); ttk.Button(row,text='暂停 / 继续',command=self.pause).pack(side='left')
  for k,label in [('transparent','完全透明背景'),('auto_color','自动背景 / 文字配色'),('hover','鼠标进入区域显示，移开隐藏'),('auto','自动阅读')]:
   v=tk.BooleanVar(value=self.s[k]); self.vars[k]=v; ttk.Checkbutton(f,text=label,variable=v,command=self.apply).pack(anchor='w',pady=3)
  for k,label in [('x','横坐标'),('y','纵坐标'),('width','宽度'),('height','高度'),('font','字体'),('size','字号'),('speed','秒 / 页')]:
   r=ttk.Frame(f); r.pack(fill='x',pady=2); ttk.Label(r,text=label,width=15).pack(side='left'); v=tk.StringVar(value=str(self.s[k])); self.vars[k]=v; ttk.Entry(r,textvariable=v,width=25).pack(side='left')
  r=ttk.Frame(f); r.pack(fill='x',pady=5); ttk.Button(r,text='应用设置',command=self.apply).pack(side='left'); ttk.Button(r,text='文字颜色',command=lambda:self.pick('fg')).pack(side='left'); ttk.Button(r,text='背景颜色',command=lambda:self.pick('bg')).pack(side='left')
  r=ttk.Frame(f); r.pack(fill='x'); ttk.Button(r,text='上一行',command=lambda:self.move(-1)).pack(side='left'); ttk.Button(r,text='下一行',command=lambda:self.move(1)).pack(side='left'); ttk.Button(r,text='隐藏设置窗口',command=self.root.iconify).pack(side='left')
  self.keys=tk.StringVar(value='Alt+Z 显隐 · Alt+X 暂停 · Alt+方向键 翻行 · Alt+C 设置'); ttk.Label(f,textvariable=self.keys,wraplength=460).pack(anchor='w',pady=8)
 def pick(self,k):
  c=colorchooser.askcolor(self.s[k])[1]
  if c: self.s[k]=c; self.apply()
 def open(self):
  p=filedialog.askopenfilename(filetypes=[('TXT 小说','*.txt'),('所有文件','*.*')]);
  if p: self.load(p,True)
 def load(self,p,notify):
  if not p: self.refresh(); return
  try: t=decode_book(Path(p).read_bytes())
  except Exception as e:
   self.error=str(e); self.refresh()
   if notify: messagebox.showerror('导入失败',str(e))
   return
  if not t.strip():
   if notify: messagebox.showerror('导入失败','文件没有可阅读文字')
   return
  self.save(); self.text=t; self.s['book']=p; self.s['pos']=min(max(0,self.s['positions'].get(p,0)),len(t)); self.error=''; self.play=False; self.refresh(); self.save()
 def save(self):
  if self.s['book']: self.s['positions'][self.s['book']]=self.s['pos']
  try: save_atomic(FILE,self.s)
  except OSError: pass
 def apply(self):
  try:
   for k,v in self.vars.items(): self.s[k]=int(v.get()) if k in ('x','y','width','height','size','speed') else v.get()
   self.s['width']=max(100,min(4000,self.s['width'])); self.s['height']=max(18,min(300,self.s['height'])); self.s['size']=max(8,min(32,self.s['size'])); self.s['speed']=max(1,min(300,self.s['speed']))
  except ValueError: messagebox.showerror('设置','请输入有效数字'); return
  self.overlay.geometry(f"{self.s['width']}x{self.s['height']}{self.s['x']:+d}{self.s['y']:+d}"); self.overlay.update_idletasks(); self.style(); self.refresh(); self.save()
 def style(self):
  bg=self.s['bg']; fg=self.s['fg']
  if self.win and self.s['auto_color']:
   try:
    # sample immediately outside overlay, not its own pixels
    dc=ctypes.windll.user32.GetDC(0); c=ctypes.windll.gdi32.GetPixel(dc,self.s['x']+8,self.s['y']-2); ctypes.windll.user32.ReleaseDC(0,dc)
    if c!=-1 and c!=4294967295:
     r,g,b=c&255,(c>>8)&255,(c>>16)&255; bg=f'#{r:02x}{g:02x}{b:02x}'; fg='#333333' if .299*r+.587*g+.114*b>140 else '#dddddd'
   except Exception: pass
  key='#ff00fe'; transparent=self.win and self.s['transparent']; actual=key if transparent else bg
  self.label.configure(bg=actual,fg=fg,font=(self.s['font'],self.s['size'])); self.overlay.configure(bg=actual)
  if sys.platform=='darwin':
   try:
    self.overlay.wm_attributes('-transparent',bool(self.s['transparent']))
    if self.s['transparent']:
     self.label.configure(bg='systemTransparent'); self.overlay.configure(bg='systemTransparent')
   except tk.TclError: pass
  if self.win:
   try: self.overlay.wm_attributes('-transparentcolor',key if transparent else '')
   except tk.TclError: pass
 def chunk(self):
  from tkinter import font
  measure=font.Font(font=self.label.cget('font')).measure
  return next_chunk(self.text,self.s['pos'],self.s['width']-10,measure)
 def refresh(self):
  line,end=self.chunk(); self.label.configure(text=line)
  name=Path(self.s['book']).name if self.s['book'] else '尚未导入小说'; percent=100*self.s['pos']/max(1,len(self.text)); self.status.set(f'{name} · {percent:.2f}% · '+('自动阅读中' if self.play else '已暂停')+(' · '+self.error if self.error else ''))
 def move(self,d):
  if not self.text:return
  if d>0:
   _,end=self.chunk()
   if end >= len(self.text):
    self.play=False
    self.refresh()
    self.save()
    return
   self.s['pos']=end
  else:
   from tkinter import font
   self.s['pos']=previous_chunk(self.text,self.s['pos'],self.s['width']-10,font.Font(font=self.label.cget('font')).measure)
  if self.s['pos']>=len(self.text): self.play=False
  self.last=time.monotonic(); self.refresh(); self.save()
 def show(self,v):
  if v==self.visible:return
  self.visible=v
  if v:
   self.style(); self.overlay.deiconify(); self.overlay.lift(); self.last=time.monotonic()
   if self.win:
    try:
     u=ctypes.windll.user32; h=u.GetParent(self.overlay.winfo_id()) or self.overlay.winfo_id(); ex=u.GetWindowLongW(h,-20); u.SetWindowLongW(h,-20,(ex|0x08000000|0x80)&~0x40000); u.SetWindowPos(h,-1,0,0,0,0,0x0013)
    except Exception:pass
  else:self.overlay.withdraw(); self.save()
 def toggle(self):
  self.armed=not self.armed; self.entered=None; self.show(self.armed and not self.s['hover']); self.play=self.armed and self.s['auto']; self.refresh()
 def pause(self):self.play=not self.play; self.last=time.monotonic(); self.refresh(); self.save()
 def drag_start(self,e):self.drag=(e.x_root-self.s['x'],e.y_root-self.s['y'])
 def drag_move(self,e):
  if self.drag:
   self.s['x']=e.x_root-self.drag[0]; self.s['y']=e.y_root-self.drag[1]; self.overlay.geometry(f"{self.s['width']}x{self.s['height']}{self.s['x']:+d}{self.s['y']:+d}"); self.vars['x'].set(str(self.s['x'])); self.vars['y'].set(str(self.s['y']))
 def drag_end(self,e):
  self.drag=None
  self.last=time.monotonic()
  self.save()
 def register(self):
  actions=[(0x5A,self.toggle),(0x58,self.pause),(0x25,lambda:self.move(-1)),(0x27,lambda:self.move(1)),(0x43,self.settings)]
  self.actions=dict(enumerate([f for _,f in actions],1))
  if self.win:
   failed=[]
   for i,(key,f) in enumerate(actions,1):
    if ctypes.windll.user32.RegisterHotKey(None,i,0x4001,key):self.hotkeys.append(i)
    else:failed.append(i)
   if failed:self.keys.set(self.keys.get()+' · 部分快捷键冲突，请使用按钮')
  else:
   for key,func in [('z',self.toggle),('x',self.pause),('Left',lambda:self.move(-1)),('Right',lambda:self.move(1)),('c',self.settings)]:self.root.bind_all(f'<Alt-{key}>',lambda e,f=func:f())
   self.keys.set('macOS 预览：快捷键仅在程序内有效')
 def settings(self):self.root.deiconify(); self.root.lift()
 def tick(self):
  if self.win:
   from ctypes import wintypes
   msg=wintypes.MSG()
   while ctypes.windll.user32.PeekMessageW(ctypes.byref(msg),None,0x312,0x312,1):
    f=self.actions.get(msg.wParam)
    if f:f()
  now=time.monotonic()
  if self.armed and self.s['hover']:
   x,y=self.root.winfo_pointerxy(); inside=self.s['x']<=x<self.s['x']+self.s['width'] and self.s['y']<=y<self.s['y']+self.s['height']
   if inside:
    if self.entered is None:self.entered=now
    if now-self.entered>=self.s['delay']/1000:self.show(True)
   else:self.entered=None; self.show(False)
  elif self.armed:self.show(True)
  if self.visible and self.play and self.text and self.drag is None:
   line,_=self.chunk()
   if now-self.last>=self.s['speed']:self.move(1)
  self.root.after(50,self.tick)
 def periodic(self):
  self.save()
  if self.visible:self.style()
  self.root.after(2000,self.periodic)
 def close(self):
  self.save()
  if self.win:
   for i in self.hotkeys:ctypes.windll.user32.UnregisterHotKey(None,i)
  self.root.destroy()
if __name__=='__main__':App().root.mainloop()
