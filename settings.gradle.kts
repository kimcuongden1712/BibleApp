pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "NgoiLoi"
include(":core")
// Domain tests can be run on a machine without the Android SDK.
if (providers.gradleProperty("coreOnly").orNull != "true") include(":app")
