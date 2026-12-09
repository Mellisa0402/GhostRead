import json, codecs, unicodedata

def decode_book(data):
    if data.startswith((codecs.BOM_UTF16_LE,codecs.BOM_UTF16_BE)): text=data.decode('utf-16')
    else:
        for enc in ('utf-8-sig','gb18030'):
            try: text=data.decode(enc); break
            except UnicodeDecodeError: continue
        else: raise ValueError('不支持的文本编码')
    return text.replace('\r\n','\n').replace('\r','\n')

def next_chunk(text,pos,width,measure):
    pos=max(0,min(pos,len(text))); out=''; i=pos
    while i<len(text):
        c=' ' if text[i].isspace() else text[i]
        if out and measure(out+c)>width: break
        out+=c; i+=1
    return out,i

def previous_chunk(text,pos,width,measure):
    i=max(0,min(pos,len(text))); out=''
    while i>0:
        c=' ' if text[i-1].isspace() else text[i-1]
        if out and measure(c+out)>width:break
        out=c+out;i-=1
    return i

def save_atomic(path,state):
    temp=path.with_suffix('.tmp');temp.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8');temp.replace(path)
