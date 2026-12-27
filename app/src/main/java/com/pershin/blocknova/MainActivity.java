package com.pershin.blocknova;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.view.View;
import android.view.WindowInsets;
import android.widget.FrameLayout;
import android.os.Build;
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
    FrameLayout root = new FrameLayout(this);
    root.setBackgroundColor(0xff070b1c);
    root.addView(gameView);
    if (Build.VERSION.SDK_INT >= 30) {
      root.setOnApplyWindowInsetsListener((view, insets) -> {
        android.graphics.Insets safe = insets.getInsets(
            WindowInsets.Type.displayCutout() | WindowInsets.Type.navigationBars());
        view.setPadding(safe.left, safe.top, safe.right, safe.bottom);
        return WindowInsets.CONSUMED;
      });
    }
    gameView.loadUrl("file:///android_asset/index.html");
    setContentView(root);
  }

  @Override protected void onPause() {
    gameView.evaluateJavascript("window.novaBackground && window.novaBackground()", null);
    gameView.onPause();
    super.onPause();
  }

  @Override protected void onResume() {
    super.onResume();
    gameView.onResume();
    gameView.evaluateJavascript("window.novaForeground && window.novaForeground()", null);
  }

  @Override protected void onDestroy() {
    if (gameView.getParent() instanceof FrameLayout) ((FrameLayout) gameView.getParent()).removeView(gameView);
    gameView.destroy();
    super.onDestroy();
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
