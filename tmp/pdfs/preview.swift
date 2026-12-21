import AppKit
import WebKit
let app = NSApplication.shared
let root=URL(fileURLWithPath: FileManager.default.currentDirectoryPath, isDirectory: true)
let web=WKWebView(frame:NSRect(x:0,y:0,width:1300,height:920))
class Preview: NSObject, WKNavigationDelegate {
 var num = 0
 func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
  DispatchQueue.main.asyncAfter(deadline:.now()+0.45){self.test()}
 }
 func test(){
  let steps=["el('next').click()", "el('tag').value='(90.4)';el('search').requestSubmit()", "el('graph').value='355/283';el('graph').onchange({target:el('graph')})","el('plus').click();jump(397)","jump(394)","jump(1,1)",""]
  let script="(()=>{let answer=[n,p,el('old').naturalWidth,el('new').naturalWidth,el('info').textContent,el('hits').innerText,document.documentElement.scrollWidth];"+steps[num]+";return answer})()"
  web.evaluateJavaScript(script) { result, error in
   print(self.num,result ?? "null",error ?? "")
   if error != nil {exit(1)}
   self.num+=1
   if self.num>=steps.count {exit(0)}
   DispatchQueue.main.asyncAfter(deadline:.now()+0.4){self.test()}
  }
 }
}
let preview=Preview()
web.navigationDelegate=preview
web.loadFileURL(root.appendingPathComponent("compare.html"),allowingReadAccessTo:root)
DispatchQueue.main.asyncAfter(deadline:.now()+24){exit(5)}
app.run()
