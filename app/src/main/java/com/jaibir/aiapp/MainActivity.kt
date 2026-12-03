package com.jaibir.aiapp

import android.content.Context
import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.launch
import java.math.BigDecimal
import java.math.RoundingMode
import java.text.DecimalFormat
import java.text.DecimalFormatSymbols
import java.util.Locale

// --- DATASTORE HELPERS FOR OFFLINE HISTORY ---
val android.content.Context.dataStore: androidx.datastore.preferences.core.Preferences<androidx.datastore.preferences.preferencesDataStore> by androidx.datastore.preferences.preferencesDataStore(name = "land_calc_prefs")

object HistoryManager {
    private val HISTORY_KEY = androidx.datastore.preferences.core.stringPreferencesKey("calculation_history")

    fun getHistoryFlow(context: Context): Flow<List<String>> {
        return context.dataStore.data.map { preferences ->
            val json = preferences[HISTORY_KEY] ?: ""
            if (json.isBlank()) emptyList() else json.split("|||")
        }
    }

    suspend fun addHistory(context: Context, entry: String) {
        context.dataStore.edit { preferences ->
            val currentJson = preferences[HISTORY_KEY] ?: ""
            val list = if (currentJson.isBlank()) mutableListOf() else currentJson.split("|||").toMutableList()
            list.add(0, entry)
            if (list.size > 20) list.removeAt(list.size - 1)
            preferences[HISTORY_KEY] = list.joinToString("|||")
        }
    }
}

// --- LAND UNIT CONVERSION ENGINE (Patwari Standards) ---
enum class LandUnit(val displayName: String, val sqFtMultiplier: BigDecimal) {
    SQ_FEET("Square Feet (sq.ft)", BigDecimal.ONE),
    SQ_YARD("Square Yards (Gaj)", BigDecimal("9")),
    MARLA("Marla (Haryana Standard)", BigDecimal("272.25")),
    KANAL("Kanal (20 Marla)", BigDecimal("5445")),
    ACRE("Acre / Killa (8 Kanal)", BigDecimal("43560")),
    HECTARE("Hectare", BigDecimal("107639.1")),
    KARAM_SQ("Square Karam (5.5ft x 5.5ft)", BigDecimal("30.25")),
    PUCCA_BIGHA("Pucca Bigha", BigDecimal("27225")),
    KACHHA_BIGHA("Kachha Bigha", BigDecimal("9075")),
    BISWA("Biswa", BigDecimal("1361.25"));

    fun convert(value: BigDecimal, target: LandUnit): BigDecimal {
        if (value.compareTo(BigDecimal.ZERO) == 0) return BigDecimal.ZERO
        val totalSqFt = value.multiply(this.sqFtMultiplier)
        return totalSqFt.divide(target.sqFtMultiplier, 6, RoundingMode.HALF_UP)
    }
}

fun formatIndianCurrency(amount: BigDecimal): String {
    val symbols = DecimalFormatSymbols(Locale("en", "IN"))
    val formatter = DecimalFormat("#,##,##0.00", symbols)
    return "₹ " + formatter.format(amount)
}

class MainActivity : ComponentActivity() {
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

    var inputAmount by remember { mutableStateOf("1") }
    var selectedUnit by remember { mutableStateOf(LandUnit.ACRE) }
    var ratePerUnit by remember { mutableStateOf("500000") }
    var rateUnit by remember { mutableStateOf(LandUnit.ACRE) }

    val historyFlow = remember { HistoryManager.getHistoryFlow(context) }
    val historyList by historyFlow.collectAsState(initial = emptyList())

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
                        Text("Haryana Land & Bigha Converter", fontWeight = androidx.compose.ui.text.font.FontWeight.Bold, fontSize = 18.sp)
                        Text("Patwari Scale: 1 Karam = 5.5 ft", fontSize = 11.sp, color = MaterialTheme.colorScheme.onPrimary.copy(alpha = 0.8f))
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primary,
                    titleContentColor = Color.White
                ),
                actions = {
                    IconButton(onClick = {
                        val summary = "Land Conversion: $inputAmount ${selectedUnit.displayName}\nTotal Area: ${totalSqFt.setScale(2, RoundingMode.HALF_UP)} sq.ft\nEstimated Price: ${formatIndianCurrency(calculatedTotalPrice)}"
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
                    // CONVERTER SCREEN
                    Card(
                        modifier = Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface),
                        elevation = CardDefaults.cardElevation(defaultElevation = 2.dp)
                    ) {
                        Column(modifier = Modifier.padding(16.dp)) {
                            OutlinedTextField(
                                value = inputAmount,
                                onValueChange = { inputAmount = it },
                                label = { Text("Enter Land Quantity") },
                                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                                modifier = Modifier.fillMaxWidth()
                            )
                            Spacer(modifier = Modifier.height(12.dp))
                            Text("Select Input Unit:", fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
                            Spacer(modifier = Modifier.height(6.dp))

                            LazyColumn(modifier = Modifier.height(140.dp)) {
                                items(LandUnit.values()) { unit ->
                                    Row(
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .clickable { selectedUnit = unit }
                                            .background(if (selectedUnit == unit) MaterialTheme.colorScheme.primary.copy(alpha = 0.1f) else Color.Transparent)
                                            .padding(horizontal = 8.dp, vertical = 6.dp),
                                        verticalAlignment = Alignment.CenterVertically
                                    ) {
                                        RadioButton(
                                            selected = selectedUnit == unit,
                                            onClick = { selectedUnit = unit }
                                        )
                                        Spacer(modifier = Modifier.width(8.dp))
                                        Text(unit.displayName, fontSize = 14.sp)
                                    }
                                }
                            }
                        }
                    }

                    Spacer(modifier = Modifier.height(16.dp))
                    Text("Converted Results (Patwari Standards)", fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.primary, fontSize = 16.sp)
                    Spacer(modifier = Modifier.height(8.dp))

                    LazyColumn(modifier = Modifier.fillMaxSize()) {
                        items(LandUnit.values()) { targetUnit ->
                            val convertedVal = selectedUnit.convert(inputValue, targetUnit)
                            Card(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .padding(vertical = 4.dp),
                                colors = CardDefaults.cardColors(containerColor = Color.White)
                            ) {
                                Row(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .padding(16.dp),
                                    horizontalArrangement = Arrangement.SpaceBetween,
                                    verticalAlignment = Alignment.CenterVertically
                                ) {
                                    Text(targetUnit.displayName, fontSize = 14.sp, fontWeight = FontWeight.Medium)
                                    Text(
                                        text = "${convertedVal.setScale(4, RoundingMode.HALF_UP)}",
                                        fontSize = 16.sp,
                                        fontWeight = FontWeight.Bold,
                                        color = MaterialTheme.colorScheme.primary
                                    )
                                }
                            }
                        }
                    }
                }
                1 -> {
                    // PRICE VALUATION SCREEN
                    Card(
                        modifier = Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)
                    ) {
                        Column(modifier = Modifier.padding(16.dp)) {
                            Text("Live Land Price Calculator", fontWeight = FontWeight.Bold, fontSize = 16.sp, color = MaterialTheme.colorScheme.primary)
                            Spacer(modifier = Modifier.height(12.dp))
                            OutlinedTextField(
                                value = inputAmount,
                                onValueChange = { inputAmount = it },
                                label = { Text("Land Quantity (${selectedUnit.displayName})") },
                                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                                modifier = Modifier.fillMaxWidth()
                            )
                            Spacer(modifier = Modifier.height(12.dp))
                            OutlinedTextField(
                                value = ratePerUnit,
                                onValueChange = { ratePerUnit = it },
                                label = { Text("Rate per ${rateUnit.displayName} (₹)") },
                                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                                modifier = Modifier.fillMaxWidth()
                            )
                            Spacer(modifier = Modifier.height(16.dp))
                            Button(
                                onClick = {
                                    scope.launch {
                                        val entry = "$inputAmount ${selectedUnit.displayName} @ $ratePerUnit/${rateUnit.displayName} = ${formatIndianCurrency(calculatedTotalPrice)}"
                                        HistoryManager.addHistory(context, entry)
                                    }
                                },
                                modifier = Modifier.fillMaxWidth(),
                                colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.primary)
                            ) {
                                Icon(Icons.Default.Save, contentDescription = "Save")
                                Spacer(modifier = Modifier.width(8.dp))
                                Text("Save Calculation to Offline Vault")
                            }
                        }
                    }

                    Spacer(modifier = Modifier.height(24.dp))
                    Card(
                        modifier = Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer)
                    ) {
                        Column(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(20.dp),
                            horizontalAlignment = Alignment.CenterHorizontally
                        ) {
                            Text("Total Estimated Valuation", fontSize = 14.sp, color = MaterialTheme.colorScheme.onPrimaryContainer)
                            Spacer(modifier = Modifier.height(8.dp))
                            Text(
                                text = formatIndianCurrency(calculatedTotalPrice),
                                fontSize = 26.sp,
                                fontWeight = FontWeight.Bold,
                                color = MaterialTheme.colorScheme.primary
                            )
                        }
                    }
                }
                2 -> {
                    // HISTORY SCREEN
                    Text("Saved Recent Calculations", fontWeight = FontWeight.Bold, fontSize = 16.sp, color = MaterialTheme.colorScheme.primary)
                    Spacer(modifier = Modifier.height(8.dp))
                    if (historyList.isEmpty()) {
                        Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                            Text("No saved calculations yet. Use the Valuation tab to save.", color = Color.Gray)
                        }
                    } else {
                        LazyColumn(modifier = Modifier.fillMaxSize()) {
                            items(historyList) { item ->
                                Card(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .padding(vertical = 4.dp),
                                    colors = CardDefaults.cardColors(containerColor = Color.White)
                                ) {
                                    Row(
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .padding(16.dp),
                                        verticalAlignment = Alignment.CenterVertically
                                    ) {
                                        Icon(Icons.Default.Bookmark, contentDescription = null, tint = MaterialTheme.colorScheme.primary)
                                        Spacer(modifier = Modifier.width(12.dp))
                                        Text(item, fontSize = 14.sp, fontWeight = FontWeight.Medium)
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
