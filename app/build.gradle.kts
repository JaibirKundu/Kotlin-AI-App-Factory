plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.plugin.compose")
}

android {
    testOptions { unitTests.isIncludeAndroidResources = true }
    namespace = "com.jaibir.aiapp"
    compileSdk = 37

    defaultConfig {
        applicationId = "com