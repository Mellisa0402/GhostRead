#ifndef WIN_H
#define WIN_H
#define W __declspec(dllimport)
typedef void *P; typedef P HWND; typedef P HDC; typedef P HANDLE; typedef P HINSTANCE; typedef P HMENU; typedef P HGDIOBJ; typedef P HFONT; typedef P HBRUSH; typedef P HCURSOR; typedef unsigned int UINT,DWORD,COLORREF; typedef int BOOL,LONG; typedef unsigned short WORD; typedef unsigned char BYTE; typedef __SIZE_TYPE__ SIZE_T; typedef unsigned long long WPARAM,UINT_PTR; typedef long long LPARAM,LRESULT,LONG_PTR; typedef unsigned short WCHAR; typedef struct{LONG x,y;} POINT; typedef struct{LONG cx,cy;} SIZE; typedef struct{LONG left,top,right,bottom;} RECT; typedef struct{HWND hwnd;UINT message;WPARAM wParam;LPARAM lParam;DWORD time;POINT pt;DWORD lPrivate;} MSG; typedef struct{HDC hdc;BOOL fErase;RECT rcPaint;BOOL fRestore,fIncUpdate;BYTE rgbReserved[32];} PAINTSTRUCT; typedef LRESULT (*WNDPROC)(HWND,UINT,WPARAM,LPARAM); typedef struct{UINT style;WNDPROC lpfnWndProc;int cbClsExtra,cbWndExtra;HINSTANCE hInstance;P hIcon;HCURSOR hCursor;HBRUSH hbrBackground;const WCHAR*lpszMenuName,*lpszClassName;} WNDCLASSW; typedef struct{DWORD lStructSize;HWND hwndOwner;HINSTANCE hInstance;const WCHAR*lpstrFilter;WCHAR*lpstrCustomFilter;DWORD nMaxCustFilter,nFilterIndex;WCHAR*lpstrFile;DWORD nMaxFile;WCHAR*lpstrFileTitle;DWORD nMaxFileTitle;const WCHAR*lpstrInitialDir,*lpstrTitle;DWORD Flags;WORD nFileOffset,nFileExtension;const WCHAR*lpstrDefExt;LPARAM lCustData;P lpfnHook;const WCHAR*lpTemplateName;P pvReserved;DWORD dwReserved,FlagsEx;} OPENFILENAMEW; typedef struct{DWORD lStructSize;HWND hwndOwner;HWND hInstance;COLORREF rgbResult;COLORREF*lpCustColors;DWORD Flags;LPARAM lCustData;P lpfnHook;const WCHAR*lpTemplateName;} CHOOSECOLORW;
#define LOWORD(x) ((unsigned short)(x))
#define HIWORD(x) ((unsigned short)((unsigned long long)(x)>>16))
#define RGB(r,g,b) ((COLORREF)((BYTE)(r)|((DWORD)(BYTE)(g)<<8)|((DWORD)(BYTE)(b)<<16)))
#define WS_CHILD 0x40000000u
#define WS_VISIBLE 0x10000000u
#define WS_TABSTOP 0x10000u
#define WS_OVERLAPPEDWINDOW 0xcf0000u
#define WS_POPUP 0x80000000u
#define WS_VSCROLL 0x200000u
#define WS_BORDER 0x800000u
#define WS_EX_TOOLWINDOW 0x80u
#define WS_EX_LAYERED 0x80000u
#define WS_EX_NOACTIVATE 0x08000000u
#define WS_EX_TRANSPARENT 0x20u
#define WM_CREATE 1
#define WM_DESTROY 2
#define WM_SIZE 5
#define WM_PAINT 15
#define WM_CLOSE 16
#define WM_ERASEBKGND 20
#define WM_COMMAND 0x111
#define WM_TIMER 0x113
#define WM_HOTKEY 0x312
#define WM_MOUSEMOVE 0x200
#define WM_LBUTTONDOWN 0x201
#define WM_LBUTTONUP 0x202
#define WM_RBUTTONUP 0x205
#define WM_MOUSEWHEEL 0x20a
#define WM_MOUSEACTIVATE 0x21
#define WM_NCHITTEST 0x84
#define WM_SETFONT 0x30
#define WM_KEYDOWN 0x100
#define WM_ACTIVATE 6
#define WM_GETTEXT 0xd
#define WM_CTLCOLORSTATIC 0x138
#define WM_CTLCOLOREDIT 0x133
#define SW_HIDE 0
#define SW_SHOW 5
#define SW_SHOWNOACTIVATE 4
#define SW_RESTORE 9
#define SWP_NOACTIVATE 0x10
#define SWP_SHOWWINDOW 0x40
#define SWP_FRAMECHANGED 0x20
#define SWP_NOMOVE 2
#define SWP_NOSIZE 1
#define HWND_TOPMOST ((HWND)-1)
#define GWL_EXSTYLE -20
#define LWA_COLORKEY 1
#define LWA_ALPHA 2
#define CB_ADDSTRING 0x143
#define CB_RESETCONTENT 0x14b
#define CB_SETCURSEL 0x14e
#define CB_GETCURSEL 0x147
#define CB_GETCOUNT 0x146
#define CB_FINDSTRINGEXACT 0x158
#define BM_GETCHECK 0xf0
#define BM_SETCHECK 0xf1
#define BST_CHECKED 1
#define BN_CLICKED 0
#define CBN_SELCHANGE 1
#define CBN_EDITCHANGE 5
#define EN_CHANGE 0x300
#define EN_KILLFOCUS 0x200
#define MF_STRING 0
#define MF_CHECKED 8
#define MF_SEPARATOR 0x800
#define TPM_RETURNCMD 0x100
#define TPM_RIGHTBUTTON 2
#define MOD_ALT 1
#define MOD_NOREPEAT 0x4000
#define VK_LEFT 0x25
#define VK_RIGHT 0x27
#define INVALID_HANDLE_VALUE ((HANDLE)-1)
#define GENERIC_READ 0x80000000u
#define OPEN_EXISTING 3
#define FILE_SHARE_READ 1
#define MB_ERR_INVALID_CHARS 8
#define OFN_EXPLORER 0x80000
#define OFN_ALLOWMULTISELECT 0x200
#define OFN_FILEMUSTEXIST 0x1000
#define OFN_NOCHANGEDIR 8
#define CC_RGBINIT 1
#define CC_FULLOPEN 2
W HINSTANCE GetModuleHandleW(const WCHAR*); W void ExitProcess(UINT); W P GetProcessHeap(void); W P HeapAlloc(P,DWORD,SIZE_T); W BOOL HeapFree(P,DWORD,P); W DWORD GetEnvironmentVariableW(const WCHAR*,WCHAR*,DWORD); W BOOL CreateDirectoryW(const WCHAR*,P); W HANDLE CreateFileW(const WCHAR*,DWORD,DWORD,P,DWORD,DWORD,HANDLE); W DWORD GetFileSize(HANDLE,DWORD*); W BOOL ReadFile(HANDLE,P,DWORD,DWORD*,P); W BOOL CloseHandle(HANDLE); W BOOL WriteFile(HANDLE,const void*,DWORD,DWORD*,P); W int MultiByteToWideChar(UINT,DWORD,const char*,int,WCHAR*,int); W DWORD GetTickCount(void); W UINT GetPrivateProfileIntW(const WCHAR*,const WCHAR*,int,const WCHAR*); W DWORD GetPrivateProfileStringW(const WCHAR*,const WCHAR*,const WCHAR*,WCHAR*,DWORD,const WCHAR*); W BOOL WritePrivateProfileStringW(const WCHAR*,const WCHAR*,const WCHAR*,const WCHAR*); W int lstrlenW(const WCHAR*); W WCHAR*lstrcpyW(WCHAR*,const WCHAR*); W WCHAR*lstrcatW(WCHAR*,const WCHAR*); W int lstrcmpiW(const WCHAR*,const WCHAR*);
W WORD RegisterClassW(const WNDCLASSW*); W HWND CreateWindowExW(DWORD,const WCHAR*,const WCHAR*,DWORD,int,int,int,int,HWND,HMENU,HINSTANCE,P); W LRESULT DefWindowProcW(HWND,UINT,WPARAM,LPARAM); W BOOL GetMessageW(MSG*,HWND,UINT,UINT); W BOOL TranslateMessage(const MSG*); W LRESULT DispatchMessageW(const MSG*); W void PostQuitMessage(int); W BOOL ShowWindow(HWND,int); W BOOL SetWindowPos(HWND,HWND,int,int,int,int,UINT); W BOOL GetWindowRect(HWND,RECT*); W BOOL GetClientRect(HWND,RECT*); W BOOL GetCursorPos(POINT*); W BOOL ScreenToClient(HWND,POINT*); W BOOL ClientToScreen(HWND,POINT*); W HWND SetCapture(HWND); W BOOL ReleaseCapture(void); W BOOL SetForegroundWindow(HWND); W BOOL IsWindowVisible(HWND); W BOOL InvalidateRect(HWND,const RECT*,BOOL); W HDC BeginPaint(HWND,PAINTSTRUCT*); W BOOL EndPaint(HWND,const PAINTSTRUCT*); W int FillRect(HDC,const RECT*,HBRUSH); W HDC GetDC(HWND); W int ReleaseDC(HWND,HDC); W HCURSOR SetCursor(HCURSOR); W HCURSOR LoadCursorW(HINSTANCE,const WCHAR*); W P LoadIconW(HINSTANCE,const WCHAR*); W BOOL RegisterHotKey(HWND,int,UINT,UINT); W BOOL UnregisterHotKey(HWND,int); W UINT_PTR SetTimer(HWND,UINT_PTR,UINT,P); W BOOL KillTimer(HWND,UINT_PTR); W BOOL SetLayeredWindowAttributes(HWND,COLORREF,BYTE,DWORD); W LONG_PTR SetWindowLongPtrW(HWND,int,LONG_PTR); W LRESULT SendMessageW(HWND,UINT,WPARAM,LPARAM); W int GetWindowTextW(HWND,WCHAR*,int); W BOOL SetWindowTextW(HWND,const WCHAR*); W int MessageBoxW(HWND,const WCHAR*,const WCHAR*,UINT); W int GetSystemMetrics(int); W BOOL SetProcessDPIAware(void); W HWND GetForegroundWindow(void); W HWND GetFocus(void); W HMENU CreatePopupMenu(void); W BOOL AppendMenuW(HMENU,UINT,UINT_PTR,const WCHAR*); W UINT TrackPopupMenu(HMENU,UINT,int,int,int,HWND,const RECT*); W BOOL DestroyMenu(HMENU); W BOOL PostMessageW(HWND,UINT,WPARAM,LPARAM); W BOOL EnableWindow(HWND,BOOL); W BOOL AdjustWindowRectEx(RECT*,DWORD,BOOL,DWORD); W BOOL UpdateWindow(HWND);
W HFONT CreateFontW(int,int,int,int,int,DWORD,DWORD,DWORD,DWORD,DWORD,DWORD,DWORD,DWORD,const WCHAR*); W HGDIOBJ SelectObject(HDC,HGDIOBJ); W BOOL DeleteObject(HGDIOBJ); W HBRUSH CreateSolidBrush(COLORREF); W int SetBkMode(HDC,int); W COLORREF SetTextColor(HDC,COLORREF); W COLORREF SetBkColor(HDC,COLORREF); W BOOL TextOutW(HDC,int,int,const WCHAR*,int); W BOOL GetTextExtentPoint32W(HDC,const WCHAR*,int,SIZE*); W COLORREF GetPixel(HDC,int,int); W BOOL Rectangle(HDC,int,int,int,int); W P GetStockObject(int); W int GetDeviceCaps(HDC,int);
W BOOL GetOpenFileNameW(OPENFILENAMEW*); W BOOL ChooseColorW(CHOOSECOLORW*); W DWORD CommDlgExtendedError(void);
typedef struct{DWORD cbSize;HWND hWnd;UINT uID,uFlags,uCallbackMessage;P hIcon;WCHAR szTip[128];DWORD dwState,dwStateMask;WCHAR szInfo[256];UINT uTimeout;WCHAR szInfoTitle[64];DWORD dwInfoFlags;BYTE guidItem[16];P hBalloonIcon;} NOTIFYICONDATAW;
W BOOL Shell_NotifyIconW(DWORD,NOTIFYICONDATAW*);
#endif

typedef struct {
    DWORD size;
    LONG width, height;
    WORD planes, bitCount;
    DWORD compression, sizeImage;
    LONG xPixelsPerMeter, yPixelsPerMeter;
    DWORD colorsUsed, colorsImportant;
} BITMAP_HEADER32;
typedef struct { BYTE operation, flags, opacity, alphaFormat; } LAYER_BLEND;
W HDC CreateCompatibleDC(HDC);
W BOOL DeleteDC(HDC);
W HGDIOBJ CreateDIBSection(HDC,const BITMAP_HEADER32*,UINT,P*,HANDLE,DWORD);
W BOOL GdiFlush(void);
W BOOL UpdateLayeredWindow(HWND,HDC,const POINT*,const SIZE*,HDC,const POINT*,COLORREF,const LAYER_BLEND*,DWORD);
