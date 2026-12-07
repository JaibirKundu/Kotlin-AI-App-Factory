package com.studio.quantum.factory

import android.os.Bundle
import android.speech.tts.TextToSpeech
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.List
import androidx.compose.material.icons.filled.Star
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import java.util.Locale

class MainActivity : ComponentActivity() {
    private var tts: TextToSpeech? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        tts = TextToSpeech(this) { status ->
            if (status == TextToSpeech.SUCCESS) {
                tts?.language = Locale("hi", "IN")
            }
        }
        setContent {
            MaterialTheme(colorScheme = darkColorScheme()) {
                GoogleOmniStudioApp(
                    appTitle = "Quantum Studio",
                    tagline = "Smart Autonomous Android Engine • Offline & Cloud Ready",
                    promptSummary = "Quantum Studio",
                    onSpeak = { speakOut(it) }
                )
            }
        }
    }

    private fun speakOut(text: String) {
        val clean = text.replace(Regex("[^\\p{L}\\p{N}\\s.,!?-]"), " ").take(350)
        tts?.speak(clean, TextToSpeech.QUEUE_FLUSH, null, "tts_id")
    }

    override fun onDestroy() {
        tts?.shutdown()
        super.onDestroy()
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun GoogleOmniStudioApp(
    appTitle: String,
    tagline: String,
    promptSummary: String,
    onSpeak: (String) -> Unit
) {
    var selectedTab by remember { mutableIntStateOf(0) }
    var noteInput by remember { mutableStateOf("") }
    val notesList = remember {
        mutableStateListOf(
            "System Ready: 120FPS Spatial Glassmorphism Active",
            "Bilingual Hindi & English Voice Engine Online",
            "Blueprint Locked: $promptSummary"
        )
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Text(
                        text = appTitle,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                        fontWeight = FontWeight.Bold
                    )
                },
                actions = {
                    FilledTonalButton(
                        onClick = { onSpeak("$appTitle. $tagline") },
                        modifier = Modifier.padding(end = 8.dp)
                    ) {
                        Text("Speak", maxLines = 1, softWrap = false)
                    }
                }
            )
        },
        bottomBar = {
            NavigationBar {
                NavigationBarItem(
                    selected = selectedTab == 0,
                    onClick = { selectedTab = 0 },
                    icon = { Icon(Icons.Default.Home, contentDescription = "Home") },
                    label = { Text("Home", maxLines = 1, softWrap = false) }
                )
                NavigationBarItem(
                    selected = selectedTab == 1,
                    onClick = { selectedTab = 1 },
                    icon = { Icon(Icons.Default.List, contentDescription = "Notes") },
                    label = { Text("Notes", maxLines = 1, softWrap = false) }
                )
                NavigationBarItem(
                    selected = selectedTab == 2,
                    onClick = { selectedTab = 2 },
                    icon = { Icon(Icons.Default.Star, contentDescription = "Theme") },
                    label = { Text("Theme", maxLines = 1, softWrap = false) }
                )
            }
        }
    ) { innerPadding ->
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(
                    Brush.verticalGradient(
                        listOf(Color(0xFF0A0F1E), Color(0xFF111C35), Color(0xFF090D16))
                    )
                )
                .padding(innerPadding)
                .padding(16.dp)
        ) {
            when (selectedTab) {
                0 -> {
                    Column(verticalArrangement = Arrangement.spacedBy(14.dp)) {
                        Card(
                            shape = RoundedCornerShape(20.dp),
                            colors = CardDefaults.cardColors(containerColor = Color(0xFF182644))
                        ) {
                            Column(modifier = Modifier.padding(18.dp)) {
                                Text(
                                    text = tagline,
                                    color = Color(0xFF60A5FA),
                                    fontSize = 14.sp,
                                    fontWeight = FontWeight.SemiBold
                                )
                                Spacer(modifier = Modifier.height(6.dp))
                                Text(
                                    text = appTitle,
                                    color = Color.White,
                                    fontSize = 22.sp,
                                    fontWeight = FontWeight.Bold
                                )
                                Spacer(modifier = Modifier.height(8.dp))
                                Text(
                                    text = promptSummary,
                                    color = Color(0xFFCBD5E1),
                                    fontSize = 14.sp
                                )
                            }
                        }
                        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                            AssistChip(
                                onClick = { onSpeak("All systems optimal at 120 FPS.") },
                                label = { Text("Voice Check", maxLines = 1) }
                            )
                            AssistChip(
                                onClick = { selectedTab = 1 },
                                label = { Text("Open Notes", maxLines = 1) }
                            )
                        }
                    }
                }
                1 -> {
                    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                        OutlinedTextField(
                            value = noteInput,
                            onValueChange = { noteInput = it },
                            modifier = Modifier.fillMaxWidth(),
                            placeholder = { Text("Write quick note...") },
                            singleLine = true
                        )
                        Button(
                            onClick = {
                                if (noteInput.isNotBlank()) {
                                    notesList.add(0, noteInput.trim())
                                    noteInput = ""
                                }
                            },
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            Text("Add Item", maxLines = 1, softWrap = false)
                        }
                        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            items(notesList) { item ->
                                Card(
                                    shape = RoundedCornerShape(14.dp),
                                    colors = CardDefaults.cardColors(containerColor = Color(0xFF1E293B))
                                ) {
                                    Text(
                                        text = item,
                                        color = Color.White,
                                        modifier = Modifier.padding(14.dp)
                                    )
                                }
                            }
                        }
                    }
                }
                else -> {
                    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                        Card(
                            shape = RoundedCornerShape(20.dp),
                            colors = CardDefaults.cardColors(containerColor = Color(0xFF132A2E))
                        ) {
                            Column(modifier = Modifier.padding(18.dp)) {
                                Text("Google-Omni Theme Engine", color = Color(0xFF34D399), fontWeight = FontWeight.Bold)
                                Spacer(modifier = Modifier.height(6.dp))
                                Text("Palette: Royal Sapphire & Emerald Dark Glass", color = Color.White)
                                Text("Performance: R8 Nano + 120FPS Ready", color = Color(0xFF94A3B8))
                            }
                        }
                    }
                }
            }
        }
    }
}
