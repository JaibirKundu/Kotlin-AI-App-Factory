package com.jaibir.aiapp

import android.content.Context
import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.launch
import java.math.BigDecimal
import java.math.RoundingMode
import java.text.DecimalFormat
import java.text.DecimalFormatSymbols
import java.util.Locale

class MainActivity : ComponentActivity() {
    companion object {
        enum class LandUnit(val displayName: String, val sqFtMultiplier: BigDecimal) {
            ACRE("Acre", BigDecimal("43560")),
            BIGHA("Bigha", BigDecimal("27225")),
            BISWA("Biswa", BigDecimal("1361.25")),
            MARLA("Marla", BigDecimal("272.25")),
            SQFT("Square Feet", BigDecimal.ONE)
        }

        object HistoryManager {
            fun getHistoryFlow(context: Context): Flow<List<String>> {
                return flowOf(emptyList())
            }
        }

        fun formatIndianCurrency(amount: BigDecimal): String {
            val formatter = DecimalFormat("#,##,##0.00", DecimalFormatSymbols(Locale("en", "IN")))
            return "₹" + formatter.format(amount)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(
                colorScheme = lightColorScheme(
                    primary = Color(0xFF1B5E20),
                    secondary = Color(0xFF388E3C),
                    tertiary = Color(0xFF81C784),
                    background = Color(0xFFF1F8E9),
                    surface = Color.White
                )
            ) {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    LandConverterApp()
                }
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LandConverterApp() {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var selectedTab by remember { mutableIntStateOf(0) }

    var inputAmount by remember { mutableStateOf<String>("1") }
    var selectedUnit: MainActivity.LandUnit by remember { mutableStateOf(MainActivity.LandUnit.ACRE) }
    var ratePerUnit by remember { mutableStateOf<String>("500000") }
    var rateUnit: MainActivity.LandUnit by remember { mutableStateOf(MainActivity.LandUnit.ACRE) }

    val historyFlow: Flow<List<String>> = remember { MainActivity.HistoryManager.getHistoryFlow(context) }
    val historyList: List<String> by historyFlow.collectAsState(initial = emptyList())

    val inputValue = inputAmount.toBigDecimalOrNull() ?: BigDecimal.ZERO
    val rateValue = ratePerUnit.toBigDecimalOrNull() ?: BigDecimal.ZERO

    val totalSqFt = inputValue.multiply(selectedUnit.sqFtMultiplier)
    val calculatedTotalPrice = when (rateUnit) {
        selectedUnit -> inputValue.multiply(rateValue)
        else -> {
            val totalRateUnits = totalSqFt.divide(rateUnit.sqFtMultiplier, 10, RoundingMode.HALF_UP)
            totalRateUnits.multiply(rateValue)
        }
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Column {
                        Text("Haryana Land & Bigha Converter", fontWeight = FontWeight.Bold, fontSize = 18.sp)
                        Text("Patwari Scale: 1 Karam = 5.5 ft", fontSize = 11.sp, color = MaterialTheme.colorScheme.onPrimary.copy(alpha = 0.8f))
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primary,
                    titleContentColor = Color.White
                ),
                actions = {
                    IconButton(onClick = {
                        val summary = "Land Conversion: $inputAmount ${selectedUnit.displayName}\nTotal Area: ${totalSqFt.setScale(2, RoundingMode.HALF_UP)} sq.ft\nEstimated Price: ${MainActivity.formatIndianCurrency(calculatedTotalPrice)}"
                        val sendIntent = Intent().apply {
                            action = Intent.ACTION_SEND
                            putExtra(Intent.EXTRA_TEXT, summary)
                            type = "text/plain"
                        }
                        context.startActivity(Intent.createChooser(sendIntent, "Share Land Summary"))
                    }) {
                        Icon(Icons.Default.Share, contentDescription = "Share Summary", tint = Color.White)
                    }
                }
            )
        },
        bottomBar = {
            NavigationBar(containerColor = MaterialTheme.colorScheme.surface) {
                NavigationBarItem(
                    icon = { Icon(Icons.Default.SwapHoriz, contentDescription = "Converter") },
                    label = { Text("Converter") },
                    selected = selectedTab == 0,
                    onClick = { selectedTab = 0 }
                )
                NavigationBarItem(
                    icon = { Icon(Icons.Default.Calculate, contentDescription = "Price Calculator") },
                    label = { Text("Valuation") },
                    selected = selectedTab == 1,
                    onClick = { selectedTab = 1 }
                )
                NavigationBarItem(
                    icon = { Icon(Icons.Default.History, contentDescription = "History") },
                    label = { Text("Saved") },
                    selected = selectedTab == 2,
                    onClick = { selectedTab = 2 }
                )
            }
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .padding(16.dp)
        ) {
            when (selectedTab) {
                0 -> {
                    Card(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(8.dp),
                        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)
                    ) {
                        Column(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(16.dp)
                        ) {
                            Text(
                                text = "Enter land amount:",
                                style = MaterialTheme.typography.titleMedium
                            )
                            OutlinedTextField(
                                value = inputAmount,
                                onValueChange = { inputAmount = it },
                                label = { Text("Amount") },
                                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number)
                            )
                        }
                    }
                }
                1 -> {
                    // Valuation tab content
                }
                2 -> {
                    // History tab content
                }
            }
        }
    }
}
