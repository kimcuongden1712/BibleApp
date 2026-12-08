package vn.ngoiloibible

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import vn.ngoiloibible.ui.BibleApp

class MainActivity : ComponentActivity() {
    private val model: BibleViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent { BibleApp(model.state.collectAsStateWithLifecycle().value, model::dispatch) }
    }

    override fun onStop() {
        model.flushReadingPosition()
        super.onStop()
    }
}
