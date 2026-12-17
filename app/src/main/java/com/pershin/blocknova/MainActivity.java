package com.pershin.blocknova;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;

public class MainActivity extends Activity {
  private WebView gameView;

  @Override public void onCreate(Bundle b) {
    super.onCreate(b);
    requestWindowFeature(Window.FEATURE_NO_TITLE);
    getWindow().setFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN, WindowManager.LayoutParams.FLAG_FULLSCREEN);
    gameView = new WebView(this);
    gameView.setBackgroundColor(0xff090d22);
    WebSettings s = gameView.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setAllowFileAccess(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    gameView.setOverScrollMode(View.OVER_SCROLL_NEVER);
    gameView.loadUrl("file:///android_asset/index.html");
    setContentView(gameView);
  }

  @Override public void onBackPressed() {
    if (gameView == null) {
      super.onBackPressed();
      return;
    }
    gameView.evaluateJavascript(
      "(window.handleAndroidBack ? window.handleAndroidBack() : false)",
      value -> {
        if (!"true".equals(value)) MainActivity.super.onBackPressed();
      }
    );
  }
}
