package app.corte

import android.annotation.SuppressLint
import android.app.AlertDialog
import android.net.Uri
import android.os.Bundle
import android.webkit.JavascriptInterface
import android.webkit.JsPromptResult
import android.webkit.JsResult
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.EditText
import android.widget.FrameLayout
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.core.view.ViewCompat
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
import org.json.JSONObject
import java.io.File
import java.util.Calendar
import java.util.Locale

class MainActivity : ComponentActivity() {
    private lateinit var webView: WebView
    private val storeFile: File get() = File(filesDir, "corte-data.json")
    private var pendingExport: String = ""
    private var jsDialog: AlertDialog? = null

    private val exportLauncher = registerForActivityResult(
        ActivityResultContracts.CreateDocument("application/json")
    ) { uri ->
        if (uri != null) writeBackup(uri) else notifyBackup("Exportação cancelada.")
    }

    private val importLauncher = registerForActivityResult(
        ActivityResultContracts.OpenDocument()
    ) { uri ->
        if (uri != null) readBackup(uri) else notifyBackup("Importação cancelada.")
    }

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        WindowCompat.setDecorFitsSystemWindows(window, false)
        WindowInsetsControllerCompat(window, window.decorView).apply {
            isAppearanceLightStatusBars = false
            isAppearanceLightNavigationBars = false
        }

        webView = WebView(this).apply {
            setBackgroundColor(0xFF0F0E0C.toInt())
            settings.apply {
                javaScriptEnabled = true
                domStorageEnabled = true
                allowFileAccess = false
                allowContentAccess = false
                blockNetworkImage = true
                blockNetworkLoads = true
                cacheMode = WebSettings.LOAD_NO_CACHE
                mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW
                builtInZoomControls = true
                displayZoomControls = false
                setSupportZoom(true)
                useWideViewPort = true
                loadWithOverviewMode = true
                textZoom = 100
            }
            isFocusable = true
            isFocusableInTouchMode = true
            addJavascriptInterface(Bridge(), "CorteAndroid")
            webChromeClient = object : WebChromeClient() {
                override fun onJsAlert(
                    view: WebView?,
                    url: String?,
                    message: String?,
                    result: JsResult?
                ): Boolean {
                    showJsAlert(message, result)
                    return true
                }

                override fun onJsConfirm(
                    view: WebView?,
                    url: String?,
                    message: String?,
                    result: JsResult?
                ): Boolean {
                    showJsConfirm(message, result)
                    return true
                }

                override fun onJsPrompt(
                    view: WebView?,
                    url: String?,
                    message: String?,
                    defaultValue: String?,
                    result: JsPromptResult?
                ): Boolean {
                    showJsPrompt(message, defaultValue, result)
                    return true
                }
            }
            webViewClient = object : WebViewClient() {
                override fun shouldOverrideUrlLoading(
                    view: WebView,
                    request: WebResourceRequest
                ): Boolean {
                    return true
                }
            }
        }
        setContentView(webView)

        ViewCompat.setOnApplyWindowInsetsListener(webView) { v, insets ->
            val bars = insets.getInsets(
                WindowInsetsCompat.Type.systemBars() or
                    WindowInsetsCompat.Type.displayCutout() or
                    WindowInsetsCompat.Type.ime()
            )
            v.setPadding(bars.left, bars.top, bars.right, bars.bottom)
            WindowInsetsCompat.CONSUMED
        }

        onBackPressedDispatcher.addCallback(
            this,
            object : OnBackPressedCallback(true) {
                override fun handleOnBackPressed() {
                    webView.evaluateJavascript(
                        "(function(){return window.CorteBack ? window.CorteBack() : false;})()"
                    ) { result ->
                        val handled = result == "true"
                        if (handled) return@evaluateJavascript
                        if (webView.canGoBack()) {
                            webView.goBack()
                        } else {
                            finish()
                        }
                    }
                }
            }
        )

        if (savedInstanceState != null) {
            webView.restoreState(savedInstanceState)
        } else {
            webView.loadUrl("file:///android_asset/index.html")
        }
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        webView.saveState(outState)
    }

    override fun onDestroy() {
        jsDialog?.setOnCancelListener(null)
        jsDialog?.dismiss()
        jsDialog = null
        (webView.parent as? android.view.ViewGroup)?.removeView(webView)
        webView.destroy()
        super.onDestroy()
    }

    private fun dismissJsDialog() {
        jsDialog?.setOnCancelListener(null)
        jsDialog?.dismiss()
        jsDialog = null
    }

    private fun showJsAlert(message: String?, result: JsResult?) {
        if (isFinishing || isDestroyed) {
            result?.cancel()
            return
        }
        dismissJsDialog()
        jsDialog = AlertDialog.Builder(this)
            .setMessage(message ?: "")
            .setPositiveButton("OK") { _, _ -> result?.confirm() }
            .setOnCancelListener { result?.cancel() }
            .setCancelable(true)
            .show()
    }

    private fun showJsConfirm(message: String?, result: JsResult?) {
        if (isFinishing || isDestroyed) {
            result?.cancel()
            return
        }
        dismissJsDialog()
        jsDialog = AlertDialog.Builder(this)
            .setMessage(message ?: "")
            .setPositiveButton("Sim") { _, _ -> result?.confirm() }
            .setNegativeButton("Não") { _, _ -> result?.cancel() }
            .setOnCancelListener { result?.cancel() }
            .setCancelable(true)
            .show()
    }

    private fun showJsPrompt(message: String?, defaultValue: String?, result: JsPromptResult?) {
        if (isFinishing || isDestroyed) {
            result?.cancel()
            return
        }
        dismissJsDialog()
        val input = EditText(this).apply {
            setText(defaultValue ?: "")
            setSelection(text.length)
        }
        val pad = (16 * resources.displayMetrics.density).toInt()
        val wrap = FrameLayout(this).apply {
            setPadding(pad, pad / 2, pad, 0)
            addView(
                input,
                FrameLayout.LayoutParams(
                    FrameLayout.LayoutParams.MATCH_PARENT,
                    FrameLayout.LayoutParams.WRAP_CONTENT
                )
            )
        }
        jsDialog = AlertDialog.Builder(this)
            .setMessage(message ?: "")
            .setView(wrap)
            .setPositiveButton("OK") { _, _ -> result?.confirm(input.text.toString()) }
            .setNegativeButton("Cancelar") { _, _ -> result?.cancel() }
            .setOnCancelListener { result?.cancel() }
            .setCancelable(true)
            .show()
    }

    inner class Bridge {
        @JavascriptInterface
        fun checkForUpdate() {
            runOnUiThread {
                val ver = runCatching { packageManager.getPackageInfo(packageName, 0).versionName }.getOrNull() ?: "1.3.5"
                AppUpdater.checkAndPrompt(this@MainActivity, "corte-final", "Corte Final", ver)
            }
        }
        /** Sininho de novidades: estado atual {version, notes, date, installed, newer, badge}. */
        @JavascriptInterface
        fun newsState(): String = newsJson()

        /** Busca a última Release se a última consulta tiver mais de 6 horas; avisa a página com window.corteNewsUpdated(). */
        @JavascriptInterface
        fun newsRefresh() {
            NewsBell.refreshIfDue(this@MainActivity, "corte-final") {
                if (!isDestroyed) webView.evaluateJavascript("window.corteNewsUpdated && window.corteNewsUpdated()", null)
            }
        }

        @JavascriptInterface
        fun newsMarkSeen() {
            NewsBell.markSeen(this@MainActivity)
        }

        @JavascriptInterface
        fun loadData(): String = readStore()

        @JavascriptInterface
        fun saveData(json: String) {
            writeStore(json)
        }

        @JavascriptInterface
        fun appVersion(): String = try {
            packageManager.getPackageInfo(packageName, 0).versionName ?: ""
        } catch (_: Exception) {
            ""
        }

        @JavascriptInterface
        fun exportData() {
            runOnUiThread { launchExport() }
        }

        @JavascriptInterface
        fun importData() {
            runOnUiThread { launchImport() }
        }
    }

    private fun readStore(): String {
        return try {
            if (storeFile.exists()) storeFile.readText(Charsets.UTF_8) else ""
        } catch (_: Exception) {
            ""
        }
    }

    private fun writeStore(json: String) {
        try {
            storeFile.writeText(json, Charsets.UTF_8)
        } catch (_: Exception) {
        }
    }

    private fun launchExport() {
        pendingExport = readStore()
        if (pendingExport.isBlank()) {
            notifyBackup("Não há dados para exportar ainda.")
            return
        }
        val cal = Calendar.getInstance()
        val name = String.format(
            Locale.US,
            "corte-final-backup-%04d-%02d-%02d.json",
            cal.get(Calendar.YEAR),
            cal.get(Calendar.MONTH) + 1,
            cal.get(Calendar.DAY_OF_MONTH)
        )
        try {
            exportLauncher.launch(name)
        } catch (_: Exception) {
            notifyBackup("Este aparelho não tem um seletor de arquivos. Não dá para salvar o backup aqui.")
        }
    }

    private fun launchImport() {
        try {
            importLauncher.launch(arrayOf("application/json", "text/plain", "text/*", "*/*"))
        } catch (_: Exception) {
            notifyBackup("Este aparelho não tem um seletor de arquivos. Não dá para abrir um backup aqui.")
        }
    }

    private fun writeBackup(uri: Uri) {
        try {
            contentResolver.openOutputStream(uri)?.use { out ->
                out.write(pendingExport.toByteArray(Charsets.UTF_8))
            } ?: throw IllegalStateException("sem destino")
            notifyBackup("Backup salvo neste aparelho.")
        } catch (e: Exception) {
            notifyBackup("Não consegui salvar o backup (${e.message ?: "erro"}). Tente outra pasta.")
        }
    }

    private fun readBackup(uri: Uri) {
        val text = try {
            contentResolver.openInputStream(uri)?.use { it.readBytes().toString(Charsets.UTF_8) }
                ?: throw IllegalStateException("arquivo vazio")
        } catch (e: Exception) {
            notifyBackup("Não consegui ler o arquivo (${e.message ?: "erro"}).")
            return
        }
        val quoted = JSONObject.quote(text)
        webView.evaluateJavascript(
            "window.CorteApp && CorteApp.onImported($quoted)",
            null
        )
    }

    private fun notifyBackup(msg: String) {
        runOnUiThread {
            val quoted = JSONObject.quote(msg)
            webView.evaluateJavascript(
                "window.CorteApp && CorteApp.onBackupStatus($quoted)",
                null
            )
        }
    }
}

private fun MainActivity.newsJson(): String {
    val installed = NewsBell.installedVersion(this, "1.3.6")
    val rel = NewsBell.cached(this)
    val o = org.json.JSONObject()
    o.put("installed", installed)
    if (rel != null) {
        o.put("version", rel.version)
        o.put("notes", NewsBell.plainNotes(rel.notes))
        o.put("date", NewsBell.formatDate(rel.publishedAt))
        o.put("newer", NewsBell.isNewer(rel.version, installed))
    }
    o.put("badge", NewsBell.badge(this, installed))
    return o.toString()
}
