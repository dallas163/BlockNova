package com.pershin.blocknova;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.JavascriptInterface;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.speech.tts.TextToSpeech;
import android.speech.tts.Voice;
import java.util.Locale;

public class MainActivity extends Activity {
  private TextToSpeech tts;
  private boolean ttsReady = false;
  @Override public void onCreate(Bundle b) {
    super.onCreate(b);
    requestWindowFeature(Window.FEATURE_NO_TITLE);
    getWindow().setFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN, WindowManager.LayoutParams.FLAG_FULLSCREEN);
    tts = new TextToSpeech(this, status -> {
      if (status == TextToSpeech.SUCCESS) {
        tts.setLanguage(new Locale("ru", "RU"));
        tts.setPitch(1.16f);
        if (tts.getVoices() != null) {
          for (Voice v : tts.getVoices()) {
            String n = v.getName().toLowerCase(Locale.ROOT);
            if (v.getLocale().getLanguage().equals("ru") &&
                (n.contains("female") || n.contains("woman") || n.contains("irina") || n.contains("alena"))) {
              tts.setVoice(v); break;
            }
          }
        }
        ttsReady = true;
      }
    });
    WebView w = new WebView(this);
    w.setBackgroundColor(0xff090d22);
    WebSettings s = w.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true);
    s.setAllowFileAccess(true); s.setMediaPlaybackRequiresUserGesture(false);
    w.addJavascriptInterface(new VoiceBridge(), "NovaVoice");
    w.setOverScrollMode(View.OVER_SCROLL_NEVER);
    w.loadUrl("file:///android_asset/index.html");
    setContentView(w);
  }
  private class VoiceBridge {
    @JavascriptInterface public void speak(String text) {
      runOnUiThread(() -> { if (ttsReady && tts != null) tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "nova-praise"); });
    }
  }
  @Override protected void onDestroy() {
    if (tts != null) { tts.stop(); tts.shutdown(); }
    super.onDestroy();
  }
  @Override public void onBackPressed() { super.onBackPressed(); }
}
